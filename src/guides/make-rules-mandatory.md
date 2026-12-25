# Make rules mandatory

A **policy** says which Rule Set, in which version, is mandatory for which
repositories and from when. It is a file in Git, so each change is reviewed. This
guide introduces the set `baseline` of
[Share rules](share-rules.md) for all repositories of `example-org`.

Before you start, the Rule Set must be registered, and the repositories should
[report from CI](connect-a-repository.md).

{{#include requirement-life.svg}}

## Write the policy

Create a repository for policies, here `governance`, and in it
`policies/policy.toml`:

```toml
{{#include ../../examples/governance/policies/policy.toml.example}}
```

It says that every repository needs `baseline` 1.0 from March and 1.1 from June,
and that `legacy-app` is excused until May.

### Choose the repositories

A **class** is a group of repositories. It selects them in one of three ways:

| `type` | Selects |
| --- | --- |
| `all` | Every repository of the organization, except forks |
| `attribute` | Repositories whose custom property on GitHub has one of the `values`. Forks are left out. The comparison is exact. For a true/false property write `"true"` or `"false"`. |
| `repositories` | Exactly those you list, forks included |

Archived repositories never belong to a class. Properties keep a policy short: a
new repository gets its requirements as soon as somebody sets its property. The
server must be allowed to read them, so ask your operator before you rely on it.

### Choose the dates

Each stage names a lowest version and the first day on which it is required. The day
begins in the [time zone of the installation](../cockpit.md#choose-what-you-see).

- **Take a date some weeks ahead.** A date in the past applies at once and turns
  every repository red that is not ready.
- **Add stages to raise the version.** The one before stays in force until then. A
  later stage cannot require a lower version.
- If many repositories need more time, move the date. Waivers are for
  [single cases](grant-an-exemption.md).

## Register the policy

1. Commit the file and check it. Nothing is sent:

   ```sh
   please register --dry-run
   ```

2. Ask your operator to [accept the repository](connect-a-repository.md#ask-your-operator)
   and create the secret `PLEASE_GATEWAY_URL`.
3. Add the [workflow that registers versions](share-rules.md#register-the-versions)
   and push to the main branch. A repository that holds only policies needs no
   `.please/`.

The content registered last applies. If somebody runs an old workflow again, the
old policy is back. Run the workflow of the newest commit again to correct this.

## Bind it to the organization

Registering makes the policy known. It takes effect when an administrator of the
organization [binds it in the cockpit](../cockpit/policies.md#bind-a-policy). In
this example they enter the repository `governance`, the branch `main` and the
folder `policies`.

This is needed once. Later changes on that branch apply as soon as they are
registered. If you move the file or rename the branch, bind it again.

## Bring everybody along

1. **Announce it.** Please Behave notifies nobody. Tell the teams the date and send
   them the link to the page of the Rule Set.
2. **Watch [Coming up](../cockpit/policies.md#coming-up).** It names who is not
   ready and why.
3. **Teams [try the set in a pull request](share-rules.md#try-it-in-a-pull-request)**
   and merge it when it passes. Their repository is then ready.
4. **Decide before the date** what happens to the rest: move the date or grant
   waivers.
5. **On the date** the requirement is in force. A repository that does not meet it is
   **To fix**. No build and no release is stopped.

## Share the work

If another team owns a Rule Set, give it a file of its own beside the policy, for
example `policies/assignments/security/assignment.toml`:

```toml
{{#include ../../examples/governance/policies/assignments/security/assignment.toml.example}}
```

The classes stay in `policy.toml`. A Rule Set that has its own file must not appear
in `policy.toml`. All files together are one policy, so you register and bind it as
before.

On GitHub, the file `CODEOWNERS` says who must approve which part:

```text
{{#include ../../examples/governance/CODEOWNERS.example}}
```

This works only if the main branch is protected and requires a review from code
owners. Without it, everybody who can push can also excuse a repository.

## Withdraw it

Take the requirement out of the file, or [unbind](../cockpit/policies.md#bind-a-policy)
the whole policy. Deleting the file changes nothing, because the content registered
last stays in force.
