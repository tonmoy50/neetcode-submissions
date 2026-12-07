class Solution:

    def encode(self, strs: List[str]) -> str:
        print(len(strs))
        if len(strs) == 0 and strs[0] == "":
            encoded_str = strs
        else:
            if len(strs) == 1:
                if strs[0] == "":
                    encoded_str = ""
            encoded_str = "_".join([word for word in strs])
        
        print(encoded_str)
        return encoded_str


    def decode(self, s: str) -> List[str]:
        if s == "_":
            return [""]
        else:
            decoded_list = s.split("_")

        print(decoded_list)
        return decoded_list