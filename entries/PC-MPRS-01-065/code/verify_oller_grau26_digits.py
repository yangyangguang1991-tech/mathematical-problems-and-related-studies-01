from pathlib import Path
digits = [1]
for _ in range(2309):
    carry = 0
    for i in range(len(digits)):
        value = 210 * digits[i] + carry
        assert 0 <= value <= 2309
        digits[i] = value % 11
        carry = value // 11
        assert 0 <= carry <= 209
    while carry:
        digits.append(carry % 11)
        carry //= 11
alphabet = '0123456789A'
computed = ''.join(alphabet[d] for d in reversed(digits))
expected = ''.join(Path(__file__).with_name('oller_grau26_base11_certificate.txt').read_text(encoding='ascii').split())
assert computed == expected
assert len(digits) == 5149 and sum(digits) == 25700
print('PASS: 5149 digits match; sum=25700; alpha=2569; eta=2>1')
