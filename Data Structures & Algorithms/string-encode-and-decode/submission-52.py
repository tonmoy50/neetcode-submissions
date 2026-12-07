class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = ""
        if len(strs) == 0:
            return ""
        elif len(strs) == 1:
            return "_"
            print(encoded_str)
        else:
           encoded_str = "_".join([word for word in strs])
        
        print(encoded_str)
        return encoded_str


    def decode(self, s: str) -> List[str]:
        if len(s) == 0:
            return []
        elif len(s) == 1:
            return [""]
        else:
            decoded_list = s.split("_")

        print(decoded_list)
        return decoded_list