# Security Policy

## Scope

This project is a local desktop quiz. It reads a JSON file given on the command line and displays questions in a Tkinter window. It does not open network connections, run external commands, or evaluate code from the question files (files are parsed with Python's standard `json` module).

The main risk to keep in mind: only open quiz files you trust. A malformed or very large JSON file can make the program exit with an error or consume memory, but it cannot execute code through the quiz engine.

## Supported versions

Only the latest version on the default branch is supported.

## Reporting a vulnerability

Please do not open a public issue for a security problem.

Use GitHub's private vulnerability reporting: go to the repository's **Security** tab, then **Report a vulnerability**. Include:

- a description of the problem and its impact,
- the steps or the JSON file needed to reproduce it,
- your Python and operating system versions.

We aim to acknowledge reports within 7 days and to publish a fix or a mitigation as soon as reasonably possible. We will credit reporters who wish it.

## Content accuracy

Quiz content is educational and written from general knowledge and from the TOSCA audit work. If you find a factually wrong question or answer, a normal issue or pull request is the right channel.
