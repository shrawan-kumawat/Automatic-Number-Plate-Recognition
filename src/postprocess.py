import re


class PlatePostProcessor:
    """
    Cleans and corrects OCR output for Indian license plates.
    """

    # Common OCR character mapping misinterpretations
    DICT_CHAR_TO_NUM = {"O": "0", "I": "1", "Z": "2", "S": "5", "B": "8", "G": "6", "T": "7"}
    DICT_NUM_TO_CHAR = {"0": "O", "1": "I", "2": "Z", "5": "S", "8": "B"}

    def is_valid(self, plate):
        """
        Validate Indian vehicle registration number.

        Examples:
        MH20DV2366
        KA02KN1826
        RJ14AB4321
        DL8CAF5032
        21BH1234AA
        """
        if not plate:
            return False

        patterns = [
            # Standard format: State(2) + District(1-2) + Series(1-3) + Number(4)
            r'^[A-Z]{2}[0-9]{1,2}[A-Z]{1,3}[0-9]{4}$',
            # Bharat Series: Year(2) + BH + Number(4) + Series(1-2)
            r'^[0-9]{2}BH[0-9]{4}[A-Z]{1,2}$'
        ]

        for pattern in patterns:
            if re.fullmatch(pattern, plate):
                return True

        return False

    def clean(self, text):
        if not text:
            return None

        # Convert to uppercase and strip non-alphanumeric characters
        text = text.upper()
        text = re.sub(r'[^A-Z0-9]', '', text)

        if len(text) < 8:
            return text  # Too short for positional character correction

        chars = list(text)

        # Basic Positional Mapping for Standard Format (e.g., KA02AB1234)
        # 1. State Code (First 2 characters MUST be letters)
        chars[0] = self.DICT_NUM_TO_CHAR.get(chars[0], chars[0])
        chars[1] = self.DICT_NUM_TO_CHAR.get(chars[1], chars[1])

        # 2. District Code (Next character is a digit)
        chars[2] = self.DICT_CHAR_TO_NUM.get(chars[2], chars[2])
        if len(chars) > 3 and chars[3] in self.DICT_CHAR_TO_NUM:
            # Check if index 3 is a digit or start of series
            chars[3] = self.DICT_CHAR_TO_NUM[chars[3]]

        # 3. Last 4 characters are almost always Digits
        for i in range(len(chars) - 4, len(chars)):
            chars[i] = self.DICT_CHAR_TO_NUM.get(chars[i], chars[i])

        return "".join(chars)