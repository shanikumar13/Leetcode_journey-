from collections import defaultdict

class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        n, m = len(s), len(sub)

        pos = defaultdict(int)
        for i, ch in enumerate(s):
            pos[ch] |= 1 << i

        allowed = defaultdict(list)
        for old, new in mappings:
            allowed[old].append(new)

        match_mask = {}
        for ch in set(sub):
            mask = pos[ch]
            for new_ch in allowed[ch]:
                mask |= pos[new_ch]
            match_mask[ch] = mask

        valid = (1 << (n - m + 1)) - 1
        for j, ch in enumerate(sub):
            valid &= match_mask[ch] >> j
            if not valid:
                return False

        return True