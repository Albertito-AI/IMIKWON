# IMIKWON · Reproducibility exercise

**A second review is requested after an initial estimate. Does the original budget still cover it?**

Use the [2 January 2027 source snapshot](https://github.com/Albertito-AI/IMIKWON/tree/754548260d317feb71d22176f73f2cf8db760c98). Write down your decision and the passage or value on which it depends before opening the guide.

<details>
<summary>Review the reasoning</summary>

Calculate both passes from synthetic input and output sizes. Record the assumptions and stop before initiating a paid request.

**Boundary of the conclusion**
An estimate is not a spending authorisation.

</details>

## Find the evidence

- [README.md](https://github.com/Albertito-AI/IMIKWON/blob/754548260d317feb71d22176f73f2cf8db760c98/README.md)
- [docs/MODEL.md](https://github.com/Albertito-AI/IMIKWON/blob/754548260d317feb71d22176f73f2cf8db760c98/docs/MODEL.md)
- [docs/COSTS.md](https://github.com/Albertito-AI/IMIKWON/blob/754548260d317feb71d22176f73f2cf8db760c98/docs/COSTS.md)
- [docs/VERIFICATION.md](https://github.com/Albertito-AI/IMIKWON/blob/754548260d317feb71d22176f73f2cf8db760c98/docs/VERIFICATION.md)

## Compare the workflow

Replay a frozen set of acceptable and unacceptable code responses under the same offline checks.

Use [Promptfoo assertions](https://www.promptfoo.dev/docs/configuration/expected-outputs/) as the reference point. Keep inputs and scoring criteria fixed. Record errors before comparing elapsed times.

- **Measure** False acceptance, false rejection and number of external calls.
- **Scope** Use recorded synthetic responses. No model, credentials or billable services are required.

This is a comparison design. It makes no claim of superiority.

## Check a local copy

The following command checks the selected bytes at the linked revision from the repository root using GNU coreutils. It reads local files only. If a file differs, check the revision and line endings before relying on it. A later revision may legitimately differ.

```sh
sha256sum --check <<'DIGESTS'
4aef470fcc571d33d11b56120e0f0ff111bb81da861061792aa153c04aa36470  README.md
250db078078c7bf742b6f4eda8d52b60588ad7bd47a59e20c041a81ba0341376  docs/MODEL.md
1b62149b42c2df8e19cf65374a31672b90384c56c4939635ee8f742eec79df2f  docs/COSTS.md
9572a9e97b2420c1a200db6f6de4d30ed50a6afcbe6acc5e909922f95c32ac99  docs/VERIFICATION.md
DIGESTS
```

These digests check the selected files. They cannot establish the correctness of a decision. Keep your source revision, evidence, decision and any unresolved issue together.
