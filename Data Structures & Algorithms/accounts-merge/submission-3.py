class UnionFind: 
    def __init__(self, n):
        self.par = [i for i in range(n)]
        self.rank = [1] * n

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
        # n - # of accounts
        # m - # of emails

        n = len(accounts)
        uf = UnionFind(n) # O(n) because par and rank are as big as the number of accounts

        emailToIndex = {} # O(m) because this scales with the number of emails because its one item per email



        # O(n * m)
        for i, account in enumerate(accounts): # O(n)
            name, emails = account[0], account[1:]
            for email in emails: # O(m)
                if email in emailToIndex:
                    uf.union(emailToIndex[email], i) # O(a(V))
                else:
                    emailToIndex[email] = i

        mergedEmails = defaultdict(list)

        # O((n*m) * a(V)) - because this scales with the number of accounts and emails
        for email, i in emailToIndex.items(): 
            par = uf.find(i) # O(a(V))
            mergedEmails[par].append(email)

        res = []

        # O(n*m log (n*m)), because this scales with each account and email + the sorting
        for parIdx, emails in mergedEmails.items():
            parent = [accounts[parIdx][0]]
            res.append(parent + sorted(emails))

        return res

        # Time Complexity: O((n * m) * log(n * m))
        # Space Complexity: O(n + m)
            