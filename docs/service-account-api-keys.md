# A key that is an identity: Google's API key binding rule

Markdown copy of <https://vanipy.com/kaji/service-account-api-keys/> . Built with AI assistance (Instinct and others). Not everything has been reviewed by Irvan.

Kaji / Research · 18 Dec 2026

Google Cloud shows one constraint as Active that most people never set: Block service account API key bindings. It stops an API key from being turned into a credential that authenticates as a service account and never expires. This note sets out what the constraint actually blocks, the exception that lets a Gemini key through untouched, what switching it off would open for every project underneath, and what to do on an individual account, where there may be nothing to switch off at all. **Checked 18 Dec 2026.**

## The constraint, and why it is already on

The console calls it **Block service account API key bindings**. The constraint id is `constraints/iam.managed.disableServiceAccountApiKeyCreation`. The two names disagree: the display name says bindings, the id says creation. What it stops is the creation of a key that is bound to a service account. There is no separate binding object to switch off, and searching the documentation for "bindings" leads to the permissions that let you make one, not to the switch.

It is a managed constraint, meaning a constraint built on the custom organization policy platform and set to true or false, and it appears on Google's list of constraints that carry a Google-managed default behavior which restricts an operation. The consequence is stated plainly on that page: if the default restricts an operation, the operation is restricted "even if you never explicitly defined an organization policy". To allow it, someone has to write a policy that overrides the parent.

That is why the row reads Active on an account where nobody remembers setting anything. An organization policy on a resource is either configured there, inherited from a parent, or the Google-managed default, and the console shows the effective state of all three. The Inactive rows in the same list are the constraints whose default is permissive. Active is not evidence that someone at the company turned this one on.

It is worth separating this from the security baseline, because the two get blamed for each other. Google enforces a bundle of seven policies on every organization created on or after 3 May 2024, and that bundle includes disabling service account key creation and upload. This constraint is not in that bundle. Its Active state comes from the managed default on the constraint itself, which is why it shows up the same way on an organization that never wrote a policy at all.

The siblings are easy to mix up, and three of them are about a different kind of credential:

| Constraint                                        | What it governs                                                           |
| ------------------------------------------------- | ------------------------------------------------------------------------- |
| `iam.managed.disableServiceAccountApiKeyCreation` | API keys bound to a service account, the subject of this note             |
| `iam.managed.disableServiceAccountKeyCreation`    | Downloadable JSON keys for a service account, and Cloud Storage HMAC keys |
| `iam.managed.disableServiceAccountKeyUpload`      | Uploading an external public key to a service account                     |
| `iam.managed.disableServiceAccountCreation`       | Creating service accounts at all                                          |
| `iam.managed.disableAccessPolicyBinding`          | Binding a V3 access policy to a resource                                  |

## What an authorization key is

Google splits API keys in two. A standard key associates a request with a project for billing and quota and does not identify a principal, so IAM cannot check whether the caller is allowed to do the operation. An authorization key is bound to a service account, and a request made with it "is processed as if you used the bound service account to make the request". Google's own one-liner: it "operates in a similar fashion to a long-lived access token".

Two APIs are named as supporting authorization keys: AI Platform (`aiplatform.googleapis.com`) and the Gemini API (`generativelanguage.googleapis.com`). An API key has no JSON file. The string is the credential, and the only thing that identifies which service account it acts as is the binding.

Two details matter for anyone who audits these. Requests authenticated with an authorization key are not recorded in service account usage metrics, which is exactly where a lot of teams look to see which service account is doing what. And this is no longer a side road: Google AI Studio has created every new key as an authorization key since 28 May 2026, and the Gemini API now rejects unrestricted standard keys. A personal project that just wants a Gemini key is creating one of these, which is why the constraint turns up in ordinary developer questions and not only in enterprise ones.

## What it blocks, exactly

The constraint reference states it in one sentence: when enforced, it "disables creation of API Keys bound to service accounts, unless the API Key's API targets are non-empty and exclusively limited to the allowedServices".

Three things follow from that wording. It blocks creation, not use: existing keys keep working, because Google's service account constraints are not retroactive. It has an exception, and the exception is the whole of the constraint's useful surface: a key whose API targets are non-empty and all inside the policy's allowed list is allowed. And the default allowed list is a single entry, `generativelanguage.googleapis.com`, so a key restricted to the Gemini API passes with no policy change at all.

Failing it looks like this:

```text
FAILED_PRECONDITION: Operation denied by org policy:
["constraints/iam.managed.disableServiceAccountApiKeyCreation":
"When enforced, disables creation of API Keys bound to service accounts."]
```

Making one at all takes three permissions beyond ordinary key work: API Keys Admin, Service Account User, and Service Account API Key Binding Admin. The third is the one specific to this: it is the permission that decides who can turn a key into an identity.

The allowlist is recent. The Organization Policy release notes date the `allowedServices` parameter to 30 June 2026, which is what turned the constraint from an off switch into a narrow allowlist. Before that it was enforce or not, with no middle setting, and that is the shape most of the advice written about it still assumes.

## Why Google ships it on

Google is not ambiguous about these keys. From the API keys page: "For APIs that create or manage resources in Google Cloud, don't use authorization keys in production. Only use authorization keys to accelerate initial exploration of Google Cloud."

The best-practices page gives the reasons, and they are the ones that answer "why is switching it off dangerous":

- API keys are sent alongside requests, so they are more likely to be exposed or logged than a credential that is exchanged for a token.

- API keys are bearer credentials. Whoever steals an authorization key authenticates as that service account and reaches everything the service account can reach.

- Authorization keys obscure the identity of the end user in audit logs. The log names the service account, not the person or the workload that used the key.

- They do not expire. The secure enterprise catalogue says it directly: "These keys don't expire and aren't recommended for production environments."

The restriction surface is narrow as well. Of the four application restrictions Google documents, websites, IP addresses, Android apps and iOS apps, only IP addresses can be applied to an authorization key. There is no referrer check and no app-signing check to fall back on.

The one exception Google names is the Gemini API in production, on the argument that it does not create resources in a project. The same page adds the condition that comes with it: make sure the service account the key is bound to holds no IAM roles. The exception is safe because the identity behind the key can do nothing but call that API.

The constraint also appears in Google's secure enterprise foundation catalogue as a required control, mapped to NIST 800-53 AC-3, AC-6, CM-7 and IA-5, with the note that the service account key creation constraint does not cover it. Two different credentials, two different switches, and closing one does not close the other.

## What turning it off would open

An organization policy is set at an organization, a folder or a project, and everything below inherits it. The switch is therefore not scoped to the one key somebody is trying to make. Turning it off at the organization turns it off for every project underneath, including the ones whose owners never hear about it.

Off means the allowlist stops mattering. Any principal holding the three permissions above can mint a key, bound to any service account it can act as, usable against any API that accepts one. That credential does not expire, cannot be narrowed to a website or an app, does not appear in service account usage metrics, and will be attributed to the service account in the audit log. Revoking it means finding it and deleting it.

The difference worth holding on to is this: a leaked standard key costs quota and money, and a leaked authorization key costs whatever the bound service account can reach. The constraint is the line between "an API key is a project's quota handle" and "an API key is a password to a robot that holds IAM roles". That is the whole reason it is on by default.

If the blocker is a specific API rather than the constraint as such, the narrow move is the same policy with that service added to the allowlist, at the project rather than the organization. In the console it is Manage policy, override the parent, add a rule, leave enforcement On and enter the service under the user-defined value. With `gcloud` it is a policy file:

```yaml
name: projects/PROJECT_ID/policies/iam.managed.disableServiceAccountApiKeyCreation
spec:
  rules:
    - enforce: true
      parameters:
        allowedServices:
          - aiplatform.googleapis.com
```

and the same file with the enforcement flipped, if it ever comes to that:

```yaml
name: projects/PROJECT_ID/policies/iam.managed.disableServiceAccountApiKeyCreation
spec:
  rules:
    - enforce: false
```

Both are applied with `gcloud org-policies set-policy spec.yaml --update-mask spec`. Setting a policy requires the Organization policy administrator role, `roles/orgpolicy.policyAdmin`, on the resource where the policy is being written.

## On an individual account

This is the part that decides whether the question has an answer at all. A personal Google account does not automatically mean no organization. Google creates a standalone organization when someone signs up for Google Cloud with a Google account: no Cloud Identity, no DNS domain, the account owner made Organization Owner and Organization Administrator, and projects created there sit under an organization resource and inherit its policies. That is why the Organization policies page opens for an individual account in the first place, and why the row is there to read.

Older projects can sit under "No organization" instead. Google's words: standalone organizations "aren't available for existing Google Cloud accounts", and changing this policy "requires an organization resource. Projects without an organization aren't supported." On a project under No organization there is no policy to edit. The Google-managed default is the whole policy, and it cannot be overridden, so the row cannot be made Inactive by anyone.

With a standalone organization the override is possible in principle, because the account holder is the organization administrator. It takes two steps that the documentation does not put in one place: grant `roles/orgpolicy.policyAdmin` to the account, which the organization administrator can do, then write the policy at the project. Whether it is a good idea is the previous section. The narrower version, a project-level policy that adds the one service you need to the allowlist, gets the same result for the API you are trying to reach and leaves every other project on the default.

If the project is under No organization and a bound key is genuinely required, the only route is to create an organization and move the project into it. Cloud Identity Free gives an organization resource and needs a domain you control. That is a larger change than the problem, and it is not something to do for one key.

## What to do instead, by what you actually need

| What you need                                                 | What to do                                                                                                  | Why                                                                                                                                               |
| ------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| A Gemini API key                                              | Create it in Google AI Studio. New keys there are authorization keys, already restricted to the Gemini API. | The Gemini API is the default allowlist entry, so nothing has to change. Keep the key restricted and out of client code.                          |
| To call Vertex AI from your machine or a server               | Application Default Credentials with your own user credentials, or service account impersonation. No key.   | Google's authentication guidance puts impersonation and ADC ahead of keys, and neither is affected by this constraint.                            |
| To call Vertex AI from CI                                     | Workload Identity Federation.                                                                               | A federated identity instead of a long-lived secret, so there is nothing to leak or rotate.                                                       |
| A bound key for another API, and you control the organization | Set a project-level policy with that service in `allowedServices`, then put an IP restriction on the key.   | The narrowest form that works, and the only restriction an authorization key accepts is IP.                                                       |
| A JSON service account key instead                            | Check `iam.managed.disableServiceAccountKeyCreation` first.                                                 | It is a different constraint, enforced by default for organizations created on or after 3 May 2024, and it is a persistent credential either way. |
| A tutorial that says to switch the constraint off             | Run it in a throwaway project, or find the step that needs the key and replace that step.                   | Google's own framing for these keys is first exploration, not production.                                                                         |

The useful question to ask back is what the key is for. Every row above replaces the key with either a credential that expires or an identity that gets logged, which is the direction Google is already pushing the Gemini API, and it is why the constraint exists rather than being an oversight someone needs to work around.

## What this note did not establish

- Whether a given console row reads Active because of the Google-managed default or because of an explicit policy inherited from above. The documentation says both produce the effective state; no real policy was inspected for this note.

- Whether a standalone organization can write this policy before the account grants itself `roles/orgpolicy.policyAdmin`. The role is documented as required; the console flow was not tried.

- Whether a project under No organization has any supported path at all. The documentation says such projects are not supported for this change, and that was not tested.

- The full list of APIs that accept authorization keys. Google's page says the list "includes" AI Platform and the Gemini API, which reads as partial.

- How the Gemini API's fast-acting enforcement against leaked authorization keys behaves in practice. That is a vendor description, not something measured here.

- The exact console labels and button order on the Organization policies page in December 2026. This note follows the documented flow rather than a screenshot.

- Nothing was created or changed to write this: no project, no organization policy, no key, no `gcloud` call.

## Sources

- Google Cloud, [Organization policy constraints](https://docs.cloud.google.com/organization-policy/reference/org-policy-constraints), including the list of automatically enforced constraints.

- Google Cloud, [Restrict IAM service account usage](https://docs.cloud.google.com/organization-policy/restrict-service-accounts), updated 10 December 2026.

- Google Cloud, [Manage API keys](https://docs.cloud.google.com/docs/authentication/api-keys).

- Google Cloud, [Best practices for managing API keys](https://docs.cloud.google.com/docs/authentication/api-keys-best-practices), updated 16 December 2026.

- Google Cloud, [Organization Policy Service release notes](https://docs.cloud.google.com/organization-policy/release-notes), entry for 30 June 2026.

- Google Cloud, [Apply organization policies](https://docs.cloud.google.com/organization-policy/apply-policies).

- Google Cloud, [Secure enterprise foundation controls](https://docs.cloud.google.com/docs/security/security-best-practices-catalog/secure-enterprise-foundations).

- Google Cloud, [Manage Google Cloud security baseline constraints](https://docs.cloud.google.com/resource-manager/docs/manage-baseline-constraints), updated 10 December 2026.

- Google Cloud, [Set up standalone organizations](https://docs.cloud.google.com/resource-manager/docs/standalone-organization-overview), updated 10 December 2026, and [Set up a Google Cloud organization resource](https://docs.cloud.google.com/resource-manager/docs/creating-managing-organization), updated 3 December 2026.

- Google Cloud, [Authentication methods](https://docs.cloud.google.com/docs/authentication), updated 17 December 2026, and [Best practices for managing service account keys](https://docs.cloud.google.com/iam/docs/best-practices-for-managing-service-account-keys).

- Google AI for Developers, [Using Gemini API keys](https://ai.google.dev/gemini-api/docs/api-key).
