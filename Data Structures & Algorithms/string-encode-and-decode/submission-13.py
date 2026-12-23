class Solution:

    def encode(self, strs: List[str]) -> str:
        encode_str = ""
        for s in strs:
            encode_str = encode_str + str(len(s)) + "#" + s
        return encode_str


    def decode(self, s: str) -> List[str]:
        decoded_strs = []
        i = 0
        while i<len(s):
            j = i
            while s[j]!="#":
                j += 1
            str_len = int(s[i:j])
            start = j+1
            end = j+str_len+1
            decoded_strs.append(s[start:end])
            i = end

        return decoded_strs