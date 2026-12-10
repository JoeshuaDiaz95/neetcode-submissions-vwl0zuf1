class Solution:

    def encode(self, strs: List[str]) -> str:
        sending_str = ""
        separator ="!"
        char_separator="@"
        for s in strs:
            for char in s:
                appending_char = ord(char) #needed to lookup this ord func
                sending_str += str(appending_char)
                sending_str += char_separator
            sending_str +=  separator
        return sending_str




    def decode(self, s: str) -> List[str]:
        decoded_strs = []
        curr_word = ""
        curr_char = ""

        for c in s:
            if "0" <= c <= "9":
                curr_char += c
            elif c == "@":
                curr_word += chr(int(curr_char)) #needed to google this chr func
                curr_char = ""
            elif c == "!":
                decoded_strs.append(curr_word)
                curr_word = ""
        return decoded_strs


