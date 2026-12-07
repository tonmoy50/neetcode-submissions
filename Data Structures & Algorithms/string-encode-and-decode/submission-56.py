class Solution:

    def encode(self, strs: List[str]) -> str:
        
        encoded_str = "_".join([word for word in strs])
        
        print(encoded_str)
        return encoded_str


    def decode(self, s: str) -> List[str]:
        # s = "_"
        decoded_list = s.split("_")

        print(decoded_list)
        return decoded_list