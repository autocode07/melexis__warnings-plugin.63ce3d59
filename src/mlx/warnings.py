import argparse
import re
import sys
import math

DOXYGEN_WARNING_REGEX = r"(?:(?:((?:[/.]|[A-Za-z]:).+?):(-?\d+):\s*([Ww]arning|[Ee]rror)|<.+>:-?\d+(?::\s*([Ww]arning|[Ee]rror))?): (.+(?:\n(?!\s*(?:[Nn]otice|[Ww]arning|[Ee]rror): )[^/<\n][^:\n][^/\n].+)*)|\s*([Nn]otice|[Ww]arning|[Ee]rror): (.+))$"
doxy_pattern = re.compile(DOXYGEN_WARNING_REGEX)

SPHINX_WARNING_REGEX = r"^(.+?:(?:\d+|None)): (DEBUG|INFO|WARNING|ERROR|SEVERE): (.+)\n?$"
sphinx_pattern = re.compile(SPHINX_WARNING_REGEX)


class WarningsPlugin:
    def __init__(self):
        self.sphinx_counter = 0
        self.doxygen_counter = 0

    def check_sphinx_warnings(self, line):
        '''
        Function for counting the number of sphinx warnings in a logfile.
        The function returns the number of warnings found
        '''
        if re.search(sphinx_pattern, line):
            self.sphinx_counter += 1

    def return_sphinx_warnings(self):
        print("{count} sphinx warnings found".format(count=self.sphinx_counter))
        return self.sphinx_counter

    def check_doxygen_warnings(self, line):
        '''
        Function for counting the number of doxygen warnings in a logfile.
        The function returns the number of warnings found
        '''
        if re.search(doxy_pattern, line):
            self.doxygen_counter += 1

    def return_doxygen_warnings(self):
        print("{count} doxygen warnings found".format(count=self.doxygen_counter))
        return self.doxygen_counter


def main():
    """TODO: Implement this function"""
    pass

