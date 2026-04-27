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
from .errors import PJFInvalidType, PJFMissingArgument, PJFBaseException
from .pjf_mutators import PJFMutators
from .pjf_mutation import PJFMutation
from .pjf_encoder import PJFEncoder
from .pjf_logger import PJFLogger
import time
import json
import sys
if sys.version_info >= (3, 0):
    import urllib.request, urllib.parse, urllib.error
else:
    import urllib

class PJFFactory(object):

    def __init__(self, configuration):
        """
        Class that represent a JSON object
        """
        self.logger = self.init_logger()
        if ["json", "json_file", "strong_fuzz", "parameters", "exclude_parameters", "url_encode", "indent",
                "utf8"] not in configuration:
            raise PJFMissingArgument("Some arguments are missing from PJFFactory object")

        self.config = configuration
        self.mutator = PJFMutation(self.config)
        other = self.config.json
        if not self.config.strong_fuzz:
            if type(other) == dict:
                self.json = other
            elif type(other) == list:
                self.json = {"array": other}
            else:
                raise PJFInvalidType(other, dict)
        else:
            if self.config.json_file:
                self.json = other
            else:
                self.json = json.dumps(other)
        self.logger.debug("[{0}] - PJFFactory successfully initialized".format(time.strftime("%H:%M:%S")))

    def __add__(self, other):
        """
        Add keys to dictionary merging with another dictionary object
        """
        self.json.update(other)
        return self

    def __sub__(self, other):
        """
        Removes keys from self dictionary based on provided list
        """
        if type(other) == list:
            for element in other:
                if element in self.json:
                    del self.json[element]
            return self
        else:
            raise PJFInvalidType(other, list)

    def __eq__(self, other):
        """
        Check if two object are equal
        """
        return self.json == other

    def __getitem__(self, item):
        """
        Extract an item from the JSON object
        """
        if type(item) == str:
            return self.json[item]
        else:
            return self.json

    def __setitem__(self, key, value):
        """
        Set a JSON attribute
        """
        self.json[key] = value

    def __contains__(self, items):
        """
        Check if JSON object contains a key
        """
        try:
            if type(items) != list:
                raise PJFInvalidType(items, list)
            ret = 0
            for item in items:
                for key in self.json:
                    if isinstance(self.json[key], PJFFactory):
                        ret += item in self.json[key]
                    elif item == key:
                        ret += 1
            return len(items) == ret
        except Exception as e:
            raise PJFBaseException(e.message if hasattr(e, "message") else str(e))

    def __repr__(self):
        """
        Represent the JSON object
        """
        return str(self.json)

    def fuzz_elements(self, element):
        """
        Fuzz all elements inside the object
        """
        pass

    def init_logger(self):
        """
        Init the default logger
        """
        pass

    @property
    def fuzzed(self):
        """
        Get a printable fuzzed object
        """
        pass

    @PJFEncoder.json_encode
    def get_fuzzed(self, indent=False, utf8=False):
        """
        Return the fuzzed object
        """
        pass
