"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        d = {}
        for inter in intervals:
            if inter.start in d:
                return False
            d[inter.start] = inter.end
        start_times = sorted(d)
        end_prev = -1
        for st in start_times:
            if end_prev > st:
                return False
            end_prev = d[st]

        return True

