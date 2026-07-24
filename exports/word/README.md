# Editable Word exports

These `.docx` files are generated from the LaTeX CV and cover letter sources so you can edit wording directly in Word before submitting applications.

| File | Source |
|------|--------|
| `Sanjay_Trivedi_Master_Resume.docx` | `cv/main_example.tex` |
| `Sanjay_Trivedi_Wealthsimple_Senior_Manager_Demand_Generation_CV.docx` | `cv/main_wealthsimple_senior_manager_demand_generation.tex` |
| `Sanjay_Trivedi_Wealthsimple_Senior_Manager_Demand_Generation_Cover_Letter.docx` | `cover_letters/cover_wealthsimple_senior_manager_demand_generation.tex` |

Regenerate after LaTeX edits:

```bash
python3 tools/export_cv_to_docx.py
```
