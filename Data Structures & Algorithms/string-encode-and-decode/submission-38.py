class Solution:

    def encode(self, strs: List[str]) -> str:
        # print(len(strs))
        if len(strs) == 0:
            return "0"
        elif len(strs) == 1:
            # print(strs)
            if len(strs[0]) > 0:
                return f"{len(strs[0])}{strs[0]}"
            else:
                return strs[0]
        else:
            encoded_str = str()
            for s in strs:
                encoded_str += f"{len(s):03d}"+s
            # print(encoded_str)
            return encoded_str
            
    def decode(self, s: str) -> List[str]:
        # print(len(s))
        if s == "0":
            # print(s)
            return []
        elif len(s) == 0:
            return [s]
        elif len(s) == 1:
            # print([s])
            return [s]
        else:
            decoded_strs = list()
            i = 0
            while i < len(s):
                print(i)
                word_cnt = int(s[i:i+3])
                str_start = i+3
                str_end = str_start+word_cnt
                st = s[str_start:str_end]
                decoded_strs.append(st)
                i = str_end
            # print(decoded_strs)
            return decoded_strs

            
        