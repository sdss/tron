__all__ = ['ASCIICmdEncoder']

import re

from tron import Misc

from .CommandEncoder import CommandEncoder


# Commander IDs that actors can parse, as in CLU's parse_legacy_command.
CMDR_ID_RE = re.compile(r'[a-z0-9]*\.[a-z0-9_\.]+', re.IGNORECASE)


class ASCIICmdEncoder(CommandEncoder):
    """ Encode commands into the simple ASCII protocol.

    Options:
        EOL:       specify the EOL string. Default is '\n'
        useCID:    whether we can meaningfully specify the CID. Uses
                   0 for the CID if False. Default is True.
        useTarget: whether the name of the Actor should be included. Default is False.
        sendCommander: whether to send the name of the commander's connection.
                   Default is False.
        sendCommanderCID: whether to send the commander ID of the command instead
                   of the connection name. Falls back to the connection name if the
                   ID is not of the form program.user (e.g. for the hub's own
                   commands). Default is False.
    """

    def __init__(self, **argv):
        CommandEncoder.__init__(self, **argv)
        self.EOL = argv.get('EOL', '\n')
        self.useCID = argv.get('useCID', True)
        self.CIDfirst = argv.get('CIDfirst', True)
        self.useTarget = argv.get('useTarget', False)
        self.sendCmdr = argv.get('sendCommander', False)
        self.sendCmdrCID = argv.get('sendCommanderCID', False)

    def encode(self, cmd):
        if self.useCID:
            if self.CIDfirst:
                ids = '%s %s ' % (cmd.actorCid, cmd.actorMid)
            else:
                ids = '%s %s ' % (cmd.actorMid, cmd.actorCid)
        else:
            ids = '%s ' % (cmd.actorMid, )

        if self.sendCmdrCID and CMDR_ID_RE.fullmatch(str(cmd.cmdrCid)):
            cmdrInfo = '%s ' % (cmd.cmdrCid)
        elif self.sendCmdr or self.sendCmdrCID:
            cmdrInfo = '%s ' % (cmd.cmdrName)
        else:
            cmdrInfo = ''

        if self.useTarget:
            e = '%s%s %s%s%s' % (cmdrInfo, cmd.actorName, ids, cmd.cmd, self.EOL)
        else:
            e = '%s%s%s%s' % (cmdrInfo, ids, cmd.cmd, self.EOL)

        if self.debug > 5:
            Misc.log('ASCIIEncoder', 'encoded: %s' % (e))

        return e
