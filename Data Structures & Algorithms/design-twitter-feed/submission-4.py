import heapq
class Twitter:

    def __init__(self):
        self.twitter = {}
        self.following = {}
        self.recent = 0
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.recent -= 1
        if not userId in self.twitter:
            self.twitter[userId] = [(self.recent,tweetId)]
        else:
            self.twitter[userId] += [(self.recent,tweetId)]
        

    def getNewsFeed(self, userId: int) -> List[int]:
        tweet_list = []
        user_list = [userId]
        feed_list = []
        if userId in self.following:
            user_list += self.following[userId]
        for user in set(user_list):
            if user in self.twitter:
                tweet_list += self.twitter[user]
        heapq.heapify(tweet_list)
        feed_len = min(len(tweet_list),10)
        for _ in range(feed_len):
            _, tweet = heapq.heappop(tweet_list)
            feed_list.append(tweet)
        return feed_list
        

    def follow(self, followerId: int, followeeId: int) -> None:
        if not followerId in self.following:
            self.following[followerId] = [followeeId]
        else:
            if not followeeId in self.following[followerId]:
                self.following[followerId] += [followeeId]

            
            
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.following:
            if followeeId in self.following[followerId]:
                self.following[followerId].remove(followeeId)
        
        
