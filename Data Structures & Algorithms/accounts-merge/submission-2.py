class UnionFind:
    def __init__(self, n):
        self.par = [i for i in range(n)]
        self.rank = [0] * n

    def find(self, x):
        while x != self.par[x]:
            self.par[x] = self.par[self.par[x]]
            x = self.par[x]
        return x
    
    def union(self, x1, x2):
        p1, p2 = self.find(x1), self.find(x2)

        if p1 == p2:
            return True

        if self.rank[p1] > self.rank[p2]:
            self.par[p2] = p1
            self.rank[p1] += self.rank[p2]
        else:
            self.par[p1] = p2
            self.rank[p2] += self.rank[p1] 

        return False


class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        
        # accounts = [
        #     ["bl" , "bl@gmail.com"],
        #     ["bl" , "bl@gmail.com"]
        # ]

        # res = [["bl", "bl@gmail.com"]]

        # main strategy: union-find
        # create union-find class
        # create a hashmap emailToIndex to store emails already seen and the index already seen
            # if an email has already been seen, we will union them together to mark that it has a parent/are-connected


        # go through each key, value in emailToIndex.items()
            # find the parent if it has one
                # create array of [parent, sorted(all the emails)]
                # append to res

        # return res

        n = len(accounts)
        uf = UnionFind(n)

        emailToIndex = {}

        for i, account in enumerate(accounts):
            name, emails = account[0], account[1:]
            for email in emails:
                if email in emailToIndex:
                    uf.union(emailToIndex[email], i)
                else:
                    emailToIndex[email] = i

        mergedEmails = defaultdict(list)
        for email, i in emailToIndex.items():
            par = uf.find(i)
            mergedEmails[par].append(email)

        res = []
        for parIdx, emails in mergedEmails.items():
            res.append([accounts[parIdx][0]] + sorted(emails))



        return res
            