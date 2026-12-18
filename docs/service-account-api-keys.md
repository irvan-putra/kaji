# A key that is an identity: Google's API key binding rule

Markdown copy of <https://vanipy.com/kaji/service-account-api-keys/> . Built with AI assistance (Instinct and others). Not everything has been reviewed by Irvan.

Kaji / Research · 18 Dec 2026

Google Cloud shows one constraint as Active that most people never set: Block service account API key bindings. It stops an API key from being turned into a credential that authenticates as a service account and never expires. This note sets out what the constraint actually blocks, the exception that lets a Gemini key through untouched, what switching it off would open for every project underneath, and the two parts of the answer for an individual account: whether the policy can be changed there at all, and the sanctioned way to call Vertex AI from an application outside Google Cloud, with the walkthrough most people follow checked against Google's own documentation. **Checked 18 Dec 2026.**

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

The console is where this becomes concrete. The Organization policies page is reached from an organization selector, and the constraint row belongs to that organization, so a project that shows this page at all has an organization resource above it, and the override is possible in principle. What the row does not tell you is who set it, which is why the default matters: nobody did.

Older projects can sit under "No organization" instead. Google's words: standalone organizations "aren't available for existing Google Cloud accounts", and changing this policy "requires an organization resource. Projects without an organization aren't supported." On a project under No organization there is no policy to edit. The Google-managed default is the whole policy, and it cannot be overridden, so the row cannot be made Inactive by anyone.

With a standalone organization the override is possible in principle, because the account holder is the organization administrator. It takes two steps that the documentation does not put in one place: grant `roles/orgpolicy.policyAdmin` to the account, which the organization administrator can do, then write the policy at the project. Whether it is a good idea is the previous section. The narrower version, a project-level policy that adds the one service you need to the allowlist, gets the same result for the API you are trying to reach and leaves every other project on the default.

If the project is under No organization and a bound key is genuinely required, the only route is to create an organization and move the project into it. Cloud Identity Free gives an organization resource and needs a domain you control. That is a larger change than the problem, and it is not something to do for one key.

## Calling Vertex AI from an external app

This is the goal that sends most people to this constraint, and the one it does not stand in the way of. Calling Vertex AI from an app outside Google Cloud takes a service account with the narrowest role that does the job, and credentials the app presents at run time. Google's authentication page for the Gemini platform, which is the API behind `aiplatform.googleapis.com`, names three places those credentials can come from, and the order is the recommendation.

1. **Workload Identity Federation.** Google's words: "The preferred method to set up authentication from outside of Google Cloud." The app trades its own platform identity, an AWS role, a GitHub Actions job, an OIDC token from any provider, for short-lived Google credentials. Nothing long-lived is stored in the app.

2. **Impersonation.** A principal holding Service Account Token Creator on the service account mints short-lived access tokens for it. Locally that is `gcloud auth application-default login --impersonate-service-account=SERVICE_ACCT_EMAIL`, which writes an ADC file the Go, Java, Node.js and Python libraries can read. The token expires, and the log records who asked for it.

3. **A service account key file.** Download a JSON key, point `GOOGLE_APPLICATION_CREDENTIALS` at it, and the client libraries pick it up. Google's own framing of when: "If you cannot use a user account or service account impersonation for local development, you can use a service account key." It is the fallback, and it is a password that never expires.

The setup in front of all three is the same two commands:

```bash
gcloud iam service-accounts create my-app \
  --display-name="External app"
gcloud projects add-iam-policy-binding PROJECT_ID \
  --member="serviceAccount:my-app@PROJECT_ID.iam.gserviceaccount.com" \
  --role=roles/aiplatform.user
```

Two notes on that role. It is the predefined role for using Vertex AI rather than administering it, and an app that only makes prediction calls can be narrower still with a custom role holding `aiplatform.endpoints.predict`. And the console no longer calls it Vertex AI User: the same role ID now displays as Agent Platform User, so a tutorial that says "grant Vertex AI User" and a console that offers "Agent Platform User" are the same step.

Now the constraint's position, which is narrower than the question assumes. It does not touch any of the three routes above. It blocks creating an API key that is bound to a service account, and a key file, an impersonated token and a federated credential are three other kinds of credential, none of them an API key.

Where it does bite is a specific shape of tutorial. The Gemini platform accepts API keys for two methods only, `generateContent` and `streamGenerateContent`. Anything else on that API cannot be called with an API key at all. So the blocked case is an app making one of those two calls, following a guide that says "create an API key", and wanting the key bound to a service account so the call carries an identity. That is exactly what the constraint refuses, and the fix is to move the app to ADC rather than to open the constraint for every project underneath.

The constraint that usually bites instead is the sibling. Downloading a JSON service account key is governed by `iam.managed.disableServiceAccountKeyCreation`, part of the baseline Google enforces on organizations created on or after 3 May 2024. On a new personal account that is the switch that says no to "create key", and it says no for the same reason: the file is a password that never expires. Its answer is the same shape, which is why the order above matters.

What "using a service account properly" comes down to, then, is four things: one service account per app, the narrowest role that works, a credential that expires rather than a file that does not, and no Owner or Editor on the service account. If the app runs on Google Cloud, attach the service account to the resource and the app holds no credential at all.

## The walkthrough, checked step by step

Vectorize publishes a how-to for connecting its RAG pipeline to Vertex AI, and it is the shape most people will follow: enable the API, create a service account, give it a role, download a JSON key, paste the key into the other service. That is an external app in exactly the sense above, so it is worth walking through. Read against Google's documentation, two of its four steps hold as written, one role choice will not work for prediction, and the last step is the one an individual account is most likely to be stopped at.

| Step                       | What the guide says                                                                                                                                                           | Checked against Google                                                                                                                                                                                                                                                                                                                                         |
| -------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Enable the API             | APIs and Services, search for Vertex AI, click Enable. The step heading says Cloud Storage, which reads like a copy-paste slip, because the action it describes is Vertex AI. | Holds. The API has to be enabled on the project before a call will work.                                                                                                                                                                                                                                                                                       |
| Create the service account | APIs and Services, Credentials, Create credentials, Service account.                                                                                                          | Holds. It is one of the documented ways to do it; `gcloud iam service-accounts create` is the same thing from a terminal.                                                                                                                                                                                                                                      |
| Grant a role               | Grant the service account the Viewer role.                                                                                                                                    | Does not hold for this job. Google documents Vertex AI User (`roles/aiplatform.user`, now displayed as Agent Platform User) for using Vertex AI, and a custom role carrying `aiplatform.endpoints.predict` for prediction only. Viewer is read-only and does not carry that permission, so expect the first call to be refused even though the account exists. |
| Create a JSON key          | Open the Keys tab, Add key, Create new key, JSON, then save the downloaded file.                                                                                              | Holds as a mechanism, and is the step most likely to fail on an individual account: creating a JSON key is what `iam.managed.disableServiceAccountKeyCreation` blocks, and that one is enforced by default on organizations created on or after 3 May 2024.                                                                                                    |

So steps 1 and 2 are fine, step 3 needs the right role, and step 4 is where the account type decides the outcome. On a project under a standalone organization created at signup, step 4 is likely to be refused. If the integration will accept an identity instead of a key file, use impersonation or federation and skip it.

If the integration only accepts a key file, that is the integration's limit and not Google's, and the key becomes the defensible exception: a service account of its own, only `aiplatform.endpoints.predict`, a key you can rotate and delete, and the understanding that the file is now a long-lived secret sitting in someone else's system. That is the case where a key is a reasonable answer. It is also the case Google warns about.

Nothing in this walkthrough meets the constraint the question started from. It creates a service account key, which is the sibling constraint. The API key binding constraint appears only in a different tutorial, the kind that says "create an API key" and hands the string to a client library.

### Which error you actually got

The two constraints are one word apart in the console and produce different messages, so the message is the fastest way to tell which one refused you.

| The message                                                                                                                 | The constraint                                                                | What it means                                                                                      |
| --------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------- |
| `FAILED_PRECONDITION: Key creation is not allowed on this service account.`                                                 | `iam.managed.disableServiceAccountKeyCreation`                                | The JSON key download. Nothing to do with the constraint this note is about.                       |
| `FAILED_PRECONDITION: Operation denied by org policy: ["constraints/iam.managed.disableServiceAccountApiKeyCreation": ...]` | `iam.managed.disableServiceAccountApiKeyCreation`, the one this note is about | An API key being bound to a service account. Switch the app to ADC rather than opening the policy. |

## The short version

| What you need                                                     | What to do                                                                                                  | Why                                                                                                                                               |
| ----------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| To call Vertex AI from an app outside Google Cloud                | Service account plus Workload Identity Federation, impersonation, or a key file as the last resort.         | None of the three is an API key, so this constraint never enters the picture.                                                                     |
| A Gemini API key                                                  | Create it in Google AI Studio. New keys there are authorization keys, already restricted to the Gemini API. | The Gemini API is the default allowlist entry, so nothing has to change. Keep the key restricted and out of client code.                          |
| A bound API key for another API, and you control the organization | Set a project-level policy with that service in `allowedServices`, then put an IP restriction on the key.   | The narrowest form that works, and the only restriction an authorization key accepts is IP.                                                       |
| A JSON service account key instead                                | Check `iam.managed.disableServiceAccountKeyCreation` first.                                                 | It is a different constraint, enforced by default for organizations created on or after 3 May 2024, and it is a persistent credential either way. |
| A tutorial that says to switch the constraint off                 | Run it in a throwaway project, or find the step that needs the key and replace that step.                   | Google's own framing for these keys is first exploration, not production.                                                                         |

The useful question to ask back is what the key is for. Every row above replaces a long-lived secret with either a credential that expires or an identity that gets logged, which is the direction Google is already pushing the Gemini API, and it is why the constraint exists rather than being an oversight someone needs to work around.

## What this note did not establish

- Whether a given console row reads Active because of the Google-managed default or because of an explicit policy inherited from above. The documentation says both produce the effective state; no real policy was inspected for this note.

- Whether a standalone organization can write this policy before the account grants itself `roles/orgpolicy.policyAdmin`. The role is documented as required; the console flow was not tried.

- Whether a project under No organization has any supported path at all. The documentation says such projects are not supported for this change, and that was not tested.

- Whether a JSON service account key is actually blocked on a standalone organization. The baseline applies to organizations created on or after 3 May 2024 and a standalone organization is created at signup, but no personal project was tested for this note.

- Whether every external app can avoid a key file. Workload Identity Federation needs the app's platform to issue a token Google can verify, and an app on a host that cannot do that may still need the key, which is why the documentation keeps the key as the last option.

- That the Viewer role fails at a prediction call. The permission list is documented and Viewer is read-only, but no call was made to see the refusal.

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

- Google Cloud, [Authenticate to Gemini platform](https://docs.cloud.google.com/vertex-ai/docs/authentication), updated 15 December 2026, and [Set up ADC for a local development environment](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment).

- Google Cloud, [Workload Identity Federation](https://docs.cloud.google.com/iam/docs/workload-identity-federation), and [Service account impersonation](https://docs.cloud.google.com/iam/docs/impersonating-service-accounts).

- Google Cloud, [Vertex AI access control](https://cloud.google.com/vertex-ai/generative-ai/docs/access-control) for the predefined roles.

- Google AI for Developers, [Using Gemini API keys](https://ai.google.dev/gemini-api/docs/api-key).

- Vectorize, [How to Create a GCP Service Account for use with Google Vertex AI](https://docs.vectorize.io/build-deploy/external-service-setup/how-to/google-vertex-ai/create-a-gcp-service-account-for-google-vertex-ai/), read 18 December 2026 as the third-party walkthrough this note checks, not as an authority.
