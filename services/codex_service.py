DIGITS = "0123456789ABCDEF"


class CodexService:

    @staticmethod
    def text_to_ascii(text: str) -> list[int]:
        """
        Convert text to ASCII values.
        """
        return [ord(char) for char in text]

    @staticmethod
    def ascii_to_text(ascii_values: list[int]) -> str:
        """
        Convert ASCII values back to text.
        """
        return "".join(chr(value) for value in ascii_values)

    @staticmethod
    def decimal_to_base(number: int, base: int) -> str:
        """
        Convert decimal number to any base (2-16).
        """

        if number == 0:
            return "0"

        result = ""

        while number > 0:
            remainder = number % base
            result = DIGITS[remainder] + result
            number //= base

        return result

    @staticmethod
    def base_to_decimal(value: str, base: int) -> int:
        """
        Convert a number from any base to decimal.
        """

        value = value.upper()

        decimal_value = 0

        for digit in value:
            decimal_value = (
                decimal_value * base
                + DIGITS.index(digit)
            )

        return decimal_value

    @staticmethod
    def encode_payload(text: str, target_base: int) -> list[str]:
        """
        Convert text into target codex.
        """

        ascii_values = CodexService.text_to_ascii(text)

        return [
            CodexService.decimal_to_base(value, target_base)
            for value in ascii_values
        ]

    @staticmethod
    def decode_payload(
            encoded_payload: list[str],
            source_base: int
    ) -> str:
        """
        Decode payload from a specific codex.
        """

        ascii_values = [
            CodexService.base_to_decimal(value, source_base)
            for value in encoded_payload
        ]

        return CodexService.ascii_to_text(ascii_values)

    @staticmethod
    def serialize_to_binary(payload: list[str]) -> str:
        """
        Serialize encoded payload to binary stream.
        """

        return " ".join(
            format(int(value, 16), "08b")
            for value in payload
        )

    @staticmethod
    def deserialize_binary(binary_stream: str) -> list[str]:
        """
        Deserialize binary stream.
        """

        values = binary_stream.split()

        return [
            format(int(value, 2), "X")
            for value in values
        ]
    
    @staticmethod
    def demonstrate_translation(
            text: str,
            source_planet: str,
            destination_planet: str,
            destination_base: int
    ):
    
        print("\n--------------------------------")
    
        print(
            f"{source_planet} → {destination_planet}"
        )
    
        print(f"Message: {text}")
    
        encoded = CodexService.encode_payload(
            text,
            destination_base
        )
    
        print(f"\nEncoded in Base {destination_base}:")
        print(encoded)
    
        decoded = CodexService.decode_payload(
            encoded,
            destination_base
        )
    
        print("\nDecoded Message:")
        print(decoded)
    
        print("--------------------------------")