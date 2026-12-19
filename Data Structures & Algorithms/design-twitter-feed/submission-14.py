
import heapq
class Twitter:

    def __init__(self):
        self.follow_dic = {}
        self.tweets = {}
        self.count = 0
        

    def postTweet(self, userId: int, tweetId: int) -> None:

        self.follow_dic.setdefault(userId, set())
        self.follow_dic[userId].add(userId)

        self.count +=1


        
        if userId not in self.tweets:
            self.tweets[userId] = [ (-self.count,tweetId)]
            heapq.heapify(self.tweets[userId])
        
        else:
            heapq.heappush( self.tweets[userId], (-self.count,tweetId) )

        

    def getNewsFeed(self, userId: int) -> List[int]:
        heap = []

        if userId not in self.follow_dic:
            return []
        for follower in self.follow_dic[userId]:

            if follower in self.tweets:
                heap.append( self.tweets[follower].copy() )

  
        heapq.heapify(heap)



        out = []
        count = 0 

        while heap:

            h = heapq.heappop(heap)

            
            val = heapq.heappop(h)
            out.append(val[1])
            if h:
                heapq.heappush(heap, h)
            count +=1
            if count == 10:
                return out
        
        return out

      

        

    def follow(self, followerId: int, followeeId: int) -> None:
        self.follow_dic.setdefault(followerId, set()).add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:

        if followerId not in self.follow_dic:
            return None
        print( self.follow_dic[followerId])

        if  followeeId not in  self.follow_dic[followerId]:
            return None

        self.follow_dic[followerId].remove(followeeId)
        
