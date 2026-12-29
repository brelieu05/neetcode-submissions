class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        deadends = set(deadends)

        q = deque() # (turns, combo)
        res = float('inf')
        seen = set()
        seen.add("0000")
        
        # returns the minimum total number of turns required to open the lock
        def bfs(curr_combo):
            nonlocal res
            q.append((0, curr_combo))

            while q:
                turns, combo = q.popleft()

                combo_str = "".join(str(x) for x in combo)

                if combo_str in deadends:
                    continue
                if combo_str == target:
                    res = turns
                    return

                for pos in range(len(combo)):
                    originalNum = combo[pos]
                    # +1
                    combo[pos] = (originalNum + 1) % 10

                    combo_str = "".join(str(x) for x in combo)

                    if combo_str not in seen:
                        seen.add(combo_str)
                        q.append((turns + 1, combo.copy()))

                    combo[pos] = originalNum

                    # -1
                    combo[pos] = (originalNum - 1) % 10
                    combo_str = "".join(str(x) for x in combo)

                    if combo_str not in seen:
                        seen.add(combo_str)
                        q.append((turns + 1, combo.copy()))

                    combo[pos] = originalNum



        bfs([0, 0, 0, 0])
        return res if res != float('inf') else -1