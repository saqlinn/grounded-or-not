"""Edit the fictional store policy or any of the answers, then run this file."""

from checker import display


RETURNS = "Customers can return physical products within 30 days."
REFUNDS = "Refunds are processed within 7 business days."
SHIPPING = "Orders over 500 rupees qualify for free shipping."
DIGITAL = "Digital products are not eligible for returns."
POLICY = " ".join((RETURNS, REFUNDS, SHIPPING, DIGITAL))

FULLY_SUPPORTED = (
    "Refunds are processed within 7 business days. "
    "Customers can return physical products within 30 days."
)
INVENTED = "Customers can return physical products within 60 days."
HALF_RIGHT = (
    "Customers can return physical products within 30 days "
    "and receive a free gift voucher."
)
CONTRADICTION = "Digital products are eligible for returns."
OFF_TOPIC = "The company provides travel insurance."
WRONG_DEADLINE = "Customers can return physical products within 7 days."


if __name__ == "__main__":
    print("Store policy")
    print(POLICY, end="\n\n")
    cases = [
        ("Two accurate claims", FULLY_SUPPORTED),
        ("Invented deadline", INVENTED),
        ("Correct deadline with an extra promise", HALF_RIGHT),
        ("Contradiction", CONTRADICTION),
        ("Off topic (no shared keywords)", OFF_TOPIC),
        ("Refund deadline used for a return", WRONG_DEADLINE),
    ]
    for number, (title, answer) in enumerate(cases, start=1):
        print(f"{number}. {title}")
        display(POLICY, answer)
