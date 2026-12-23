Minimal Motzkin sums for the Clifton–Harris–Khaqan backgammon question
Haobo Ma and Wenlin Zhang, CC BY 4.0

Run tectonic note.tex with Tectonic 0.17.0 or run pdflatex note.tex twice.
The references are embedded. The two links in the final paragraph give the
Lean sources. The declaration increasingPrefix_count_eq_signed_motzkin
proves equation (2) for 0 <= k <= n. The series calculation in Section 2
and the sign and uniqueness arguments in Section 3 are written proofs.

Run python3 verify.py with Python 3.9 or later, using the standard library.
The program compares equation (2) with direct parking for 0 <= k <= n <= 7,
with path counts by height and returns for 0 <= k <= n <= 24, and with
Levinstein's Theorem 1 for 1 <= k <= n <= 24. It also checks the diagonal
and coefficient signs through k = 24. The proof of minimality covers
finite linear combinations with fixed shifts and real constant coefficients.
