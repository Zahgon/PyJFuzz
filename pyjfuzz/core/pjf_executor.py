"""
The MIT License (MIT)

Copyright (c) 2016 Daniele Linguaglossa <d.linguaglossa@mseclab.com>

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NON INFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""

from .errors import PJFInvalidType, PJFProcessExecutionError, PJFBaseException
from threading import Thread
from subprocess import PIPE
from .pjf_logger import PJFLogger
from select import error
import subprocess
import signal
import time
import sys

class PJFExecutor(object):
    """
    Main class used to spawn and kill processes
    """

    def __init__(self, arg=None):
        """
        Init the main class
        """
        self.logger = self.init_logger()
        self.process = None
        self._out = ""
        self.return_code = 0
        self._in = ""
        self.logger.debug("[{0}] - PJFExecutor successfully initialized".format(time.strftime("%H:%M:%S")))

    def spawn(self, cmd, stdin_content="", stdin=False, shell=False, timeout=2):
        """
        Spawn a new process using subprocess
        """
        pass

    def get_output(self, stdin_content, stdin):
        """
        Try to get output in a separate thread
        """
        pass

    def finish_read(self, timeout=2, stdin_content="", stdin=False):
        """
        Wait until we got output or until timeout is over
        """
        pass

    def close(self):
        """
        Terminate the newly created process
        """
        pass

    def init_logger(self):
        """
        Init the default logger
        """
        pass
