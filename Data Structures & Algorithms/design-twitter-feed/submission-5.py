import heapq
class Twitter:

    def __init__(self):
        self.tweetmap = {}
        self.followmap = {}
        self.counter = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.counter -= 1
        if userId not in self.tweetmap:
            self.tweetmap[userId] = []
        self.tweetmap[userId].append((self.counter, tweetId))

    def getNewsFeed(self, userId: int) -> List[int]:
        min_heap = []
        user_set = set()
        user_set.add(userId)
        if userId in self.followmap:
            user_set.update(self.followmap[userId])
        for user in user_set:
            if user in self.tweetmap:
                min_heap.extend(self.tweetmap[user])
        heapq.heapify(min_heap)
        result = []
        for _ in range(min(10, len(min_heap))):
            _, tweetid = heapq.heappop(min_heap)
            result.append(tweetid)
        return result
        

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.followmap:
            self.followmap[followerId] = set()
        self.followmap[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.followmap:
            if followeeId in self.followmap[followerId]:
                self.followmap[followerId].remove(followeeId)

        
