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
            return False

        if self.rank[p1] > self.rank[p2]:
            self.par[p2] = p1
            self.rank[p1] += self.rank[p2]
        else:
            self.par[p1] = p2
            self.rank[p2] += self.rank[p1]
        return True

    # par = [0, 1, 2, 3]
    # rank = [0, 0, 0, 0]
    # [[0, 1], [1, 2], [2, 3]]

class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        n = len(accounts)
        uf = UnionFind(n)

        emailToAcc = {} # email -> index of acc

        # neet@gmail.com : 0, 

        res = []
        for i, acc in enumerate(accounts):
            for email in acc[1:]:
                # if the email already exists in the hashmap
                if email in emailToAcc:
                    # this email belongs to the account at index i and also in this previous email, thus we need to combine them
                    uf.union(i, emailToAcc[email])
                else:
                    # map the email to the index
                    emailToAcc[email] = i
        emailGroup = defaultdict(list) # index of acc : list of emails, the merged set
        for email, i in emailToAcc.items():
            leader = uf.find(i) 
            emailGroup[leader].append(email)

        res = []
        for i, emails in emailGroup.items():
            name = accounts[i][0]
            res.append([name] + sorted(emailGroup[i]))
        return res

        