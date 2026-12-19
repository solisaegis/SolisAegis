set -eu
for n in GLRIC_Author_Review_6_1 GLRIC_Appendices_6_1; do
pandoc "$n.md" -s -V geometry:margin=0.94in -V fontsize=11pt -V colorlinks=true -H layout.tex -o "$n.tex"
for i in 1 2; do pdflatex -interaction=nonstopmode -halt-on-error "$n.tex" > "$n.build" || { tail -20 "$n.build"; exit 1; }; done
grep -E 'Overfull|Missing character|Output written' "$n.build" || true
done
