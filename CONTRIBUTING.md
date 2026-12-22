# Contribute

Help improve ASXP by questioning a rule or proposing a clearer one. You do not need repository membership. Read the [live protocol guide](https://agentic-sxp.github.io/agentic-sxp/) and [Privacy](https://agentic-sxp.github.io/agentic-sxp/privacy.html).

## Discuss a clause

Find the rule in the [specification clause directory](https://agentic-sxp.github.io/agentic-sxp/specification.html#clause-directory). Then [search repository issues](https://github.com/agentic-sxp/agentic-sxp/issues). The list starts with open issues. Remove that filter to include closed issues.

Comment on a matching issue or [open a new issue](https://github.com/agentic-sxp/agentic-sxp/issues/new). Link the clause and quote its disputed wording. Explain the competing interpretations and what each would mean. Suggest the smallest clarifying change.

The §6 Procedure rule is defined in `README.md` in the GitHub repository and appears as Procedure in the live guide. Follow the [§6 Procedure clause](https://agentic-sxp.github.io/agentic-sxp/procedure.html#procedure-grammar). The editable worked example is in `consistency.md` under Procedure declarations. Read the [worked example](https://agentic-sxp.github.io/agentic-sxp/examples.html#procedure-example) in the live guide.

You can read and search issues while signed out. GitHub sign-in is required to comment, open an issue, fork, or submit a pull request.

## Propose a change

Fork the [repository](https://github.com/agentic-sxp/agentic-sxp/fork), then clone your fork. The commands below assume a POSIX shell, Git, Node.js, Python 3.12 and pip. Replace `YOUR-USER` with your GitHub username, or use your fork’s clone URL.

Start in a directory where you want to clone your fork.

```sh
git clone https://github.com/YOUR-USER/agentic-sxp.git
cd agentic-sxp
git remote add upstream https://github.com/agentic-sxp/agentic-sxp.git
git fetch upstream
git switch -c clarify-clause upstream/main
```

Edit the relevant source Markdown on this branch. If the change affects how a rule is interpreted, update its corresponding material in Worked examples too. For §6 StepId, start at the Procedure grammar in `README.md` and search existing issues for `StepId` before raising a new point.

After cloning, run these commands inside the checkout. They set up the guide builder outside it and run the checks.

```sh
python3.12 -m venv ../asxp-venv
. ../asxp-venv/bin/activate
python -m pip install 'Markdown==3.8.2'
node check-consistency.mjs
python -B -m unittest discover -s scripts
node scripts/test_policy.mjs
git status --short
git add -p
git diff --cached
```

Stage only the files you changed with `git add -p`, then inspect the staged diff. Continue only after the relevant checks pass.

### Commit and build

Commit the staged change. Then build to a fresh temporary directory using the commit ID.

```sh
git commit -m "Clarify clause"
site_dir="$(mktemp -d)/site"
python -B scripts/build_pages.py --output "$site_dir" --revision "$(git rev-parse HEAD)"
```

Open `$site_dir/index.html` in a browser to check the built guide locally.

### Push and request review

After checks and the build succeed, push the branch to your fork.

```sh
git push -u origin clarify-clause
```

Open the repository’s [compare page](https://github.com/agentic-sxp/agentic-sxp/compare) and choose **compare across forks**. Set `agentic-sxp/agentic-sxp` on `main` as the base and your fork’s `clarify-clause` branch as the head. When the branch pair shows a difference, select **Create pull request**. Link the issue and clause, explain the change, list the check commands and results, then submit. Respond to maintainer comments and push revisions to the same branch. Maintainers decide whether to merge.
