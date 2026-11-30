from collections import deque

class HitCounter:
    def __init__(self):
        # Queue of timestamps, one per hit.
        # Oldest hit at the FRONT (left), newest at the BACK (right).
        # Time only goes up, so the queue is always in order on its own.
        self.hits = deque()

    def hit(self, timestamp: int) -> None:
        # A request happened at this second → add it to the back.
        self.hits.append(timestamp)

    def getHits(self, timestamp: int) -> int:
        # Remove hits from the front while they're 300+ seconds old.
        # (>= 300 because a hit exactly 300 seconds ago is OUTSIDE the window:
        #  at t = 301, the hit at t = 1 must not count.)
        # Check "self.hits" first so we never look at an empty queue.
        while self.hits and timestamp - self.hits[0] >= 300:
            self.hits.popleft()          # O(1) removal from the front

        # Everything left is within the last 300 seconds.
        return len(self.hits)