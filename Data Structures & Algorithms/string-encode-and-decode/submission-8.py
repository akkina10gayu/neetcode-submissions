class Solution:

    def encode(self, strs: List[str]) -> str:
        if strs:
            encode_str = '_&_'.join(strs)
            return encode_str
        elif len(strs)==1 and strs[0] == '':
            return ""
        else:
            return "None"

    def decode(self, s: str) -> List[str]:
        if s == "None":
            return []
        if s:
            return s.split("_&_")
        elif s == '':
            return [""]