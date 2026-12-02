class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        for s in strs:
            length = len(s)
            res.append(str(length)+"#"+s)
        return "".join(res)

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0

        while i < len(s):
            # 1. Start j at i, move j forward until s[j] == "#"
            j = i
            while s[j] != "#":
                j += 1
            # 2. Convert s[i:j] to an integer 'length'
            length = int(s[i:j])
            
            # 3. Slice the word starting at j + 1 and append to res
            res.append(s[j+1:j+1+length])
            # 4. Update i to point to the start of the next number
            i = j+1+length
        return res
                
