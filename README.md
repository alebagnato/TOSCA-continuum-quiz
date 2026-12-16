# TOSCA Audit Quiz

A small desktop quiz (Python, Tkinter) to learn the concepts behind TOSCA-driven governance of heterogeneous computing continuums and the 21 rules of the architectural auditor used with [Modelio TOSCA Designer](https://github.com/Modelio-R-D/ToscaDesigner).

The quiz engine is generic: all questions, answer options and correct answers live in a JSON file given as input. Everything is in English.

![Screenshot of the quiz window](docs/screenshot.png)

## Quizzes included

All question files are in the `questions/` directory.

| File | Topic | Questions |
|---|---|---|
| `questions/audit_rules.json` | The 21 audit rules, their severities, exit codes and output formats | 34 |
| `questions/general_knowledge.json` | K3s clusters, accelerator nodes, scaling policies, ARM32/ARMv7, FPGA/NPU, x86_64/AArch64 | 32 |
| `questions/hardware_tiers.json` | The three hardware tiers and the binary compatibility wall between them | 24 |
| `questions/tosca_iac_modelio.json` | The TOSCA standard, classic IaC tools, Modelio TOSCA Designer, governance and sovereignty | 25 |

## Requirements

- Python 3.8 or later
- Tkinter (bundled with most Python installers; on Debian/Ubuntu: `sudo apt install python3-tk`)

No other dependency. The program makes no network access.

## Usage

```
python3 quiz.py questions/audit_rules.json
python3 quiz.py questions/general_knowledge.json
python3 quiz.py questions/hardware_tiers.json
python3 quiz.py questions/tosca_iac_modelio.json
```

Without an argument, `quiz.py` loads `questions/audit_rules.json`.

Questions are shuffled at each game. Pick an answer, press Validate to see the result and the explanation, then Next. A final score is shown at the end, with the option to play again.

## Write your own quiz

Create a JSON file with this structure:

```json
{
  "title": "My quiz",
  "questions": [
    {
      "category": "Optional label shown next to the score",
      "question": "Which severity does ARCH-001 have?",
      "options": ["INFO", "WARNING", "CRITICAL", "ERROR"],
      "answer": 2,
      "explanation": "Optional text shown after validation."
    }
  ]
}
```

- `answer` is the 0-based index of the correct option in `options`.
- `category` and `explanation` are optional.
- `title` and `questions` are required. A wrong `answer` index makes the program exit with an error message.

Put it in the `questions/` directory and run `python3 quiz.py questions/my_quiz.json`.

## Contributing

Issues and pull requests are welcome: new questions, corrections, new quiz files. Please keep one fact per question, give each question one clearly correct option, and add a short explanation.

## Security

See [SECURITY.md](SECURITY.md).

## License

Released under the GNU General Public License v3.0, the same license as the main [TOSCA-continuum-governance](https://github.com/Modelio-R-D/TOSCA-continuum-governance) repository. See [LICENSE](LICENSE).
