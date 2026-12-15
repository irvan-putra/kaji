# Practice labs: paid platforms and free routes beside them

Markdown copy of <https://vanipy.com/kaji/practice-labs/> . Built with AI assistance (Instinct and others). Not everything has been reviewed by Irvan.

Kaji / Research · 15 Dec 2026

The starting point was a discussion among engineers about what it costs to learn to build systems rather than to write code. The claim was that writing code fits on a laptop, but building a system, with several machines, a database, a queue and a network between them, wants a lab, and the commercial labs are priced for companies. One person described their own lab as a large amount of memory, a graphics card, and paid keys to model providers. Another ran Kubernetes inside a single machine. Someone remembered the shared computer shops where you rented a machine by the hour, and compared today's equivalent to a retreat where you borrow a lab and other people's company. Vendor training was mentioned too, with its guided workshops. **Checked 15 Dec 2026.**

**Proven vs not.** Every price below was read from the provider's own page on 15 Dec 2026, and the rupiah figures were converted here at Rp18,440 per US dollar, the rate quoted in Jakarta that morning. Where a paragraph is reasoning rather than a source, it says "our reading". What could not be checked is listed under Unverified, and it is a longer list than usual, because several of these platforms do not publish the numbers a buyer would want.

## What the discussion was about

No names, as usual. The substance:

- Learning to write code needs a laptop. Learning to run a system, where several programs live on several machines and have to survive one of them dying, needs more than a laptop: somewhere to put the other machines, and permission to break them.
- The paid practice platforms sell that. The two named were the vendor training subscriptions from Amazon and Google, which include hands-on labs in a real cloud account that resets when you finish.
- One engineer's own lab was 64 GB of memory, a 24 GB graphics card, and paid keys to hosted model providers. Another used a tool that runs Kubernetes inside one machine, which is the cheap end of the same idea.
- The shared computer shop, where you rented a machine by the hour, is gone. The comparison offered was a retreat where you borrow a lab, a room and other people's company for a few weeks.
- Vendor training also runs free workshops, which is the part people forget when they price the whole thing.

Our reading: the discussion is really about three different purchases being treated as one. A place to run software, a path to follow while learning it, and a room with people in it are sold together by the platforms, and only the first of them is genuinely expensive. The rest have free routes, with limits worth knowing.

## What a lab means here

The words below get used loosely, so here is what each one means in this note.

- **A container** is a program packed with everything it needs to run, so it behaves the same on your laptop and on a server.
- **Kubernetes** is a system that runs containers across several machines and restarts them when one fails. It is the thing most of these labs exist to teach.
- **A cluster** is the group of machines Kubernetes runs on. **A node** is one machine in it.
- **The control plane** is the part of Kubernetes that decides where things run. A **managed** control plane is one the provider runs for you, so you never touch it.
- **A sandbox** is a disposable copy of a provider's services: an account that resets, with no bill at the end.
- **A graphics card** with a lot of memory (**VRAM**) is what trains and serves AI models. A 24 GB card is a common consumer size.
- **An emulator** is software that pretends to be a cloud service on your own machine.

## The managed Kubernetes cluster

What the paid platforms sell: a cluster that is already running, with a control plane someone else upgrades and keeps available, load balancers that get a public address, and machines that can be added or removed on demand.

| Where                    | Published rate, 15 Dec 2026                                                                                                                                  | What a small lab costs a month               |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------- |
| Amazon EKS               | $0.10 per cluster per hour ([pricing](https://aws.amazon.com/eks/pricing/), [FAQ](https://aws.amazon.com/eks/faqs/))                                         | about $73 before any machine                 |
| Google GKE               | $0.10 per cluster per hour, with $74.40 of credit a month for one zonal or Autopilot cluster ([pricing](https://cloud.google.com/kubernetes-engine/pricing)) | nothing for that one cluster, machines extra |
| Azure AKS, free tier     | no charge for the control plane, and no uptime guarantee ([tiers](https://learn.microsoft.com/en-us/azure/aks/free-standard-pricing-tiers))                  | machines only                                |
| DigitalOcean Kubernetes  | $12 per node per month, control plane included ([pricing](https://www.digitalocean.com/pricing/kubernetes))                                                  | from $12                                     |
| Linode Kubernetes Engine | managed control plane at no extra cost, nodes billed separately ([product page](https://www.linode.com/products/kubernetes/))                                | node prices only                             |

The free route runs the same software on hardware you already have:

- **kind** runs a Kubernetes cluster inside containers on one machine. It needs a container runtime and nothing else ([quick start](https://kind.sigs.k8s.io/docs/user/quick-start/)).
- **minikube** runs one on a virtual machine or a container, and publishes what it needs: 2 CPUs, 2 GB of free memory, 20 GB of disk ([start here](https://minikube.sigs.k8s.io/docs/start/)).
- **k3s** is a smaller Kubernetes that runs on a real machine, including a cheap server or a small board computer. Its documented minimums are 2 CPU cores and 2 GB of memory for the machine that runs the control plane, and 1 core and 512 MB for a worker ([requirements](https://docs.k3s.io/installation/requirements)).
- **k0s** is the same idea as a single binary ([project](https://k0sproject.io/)).
- **Talos Linux** is a whole operating system whose only job is to run Kubernetes, free under the Mozilla Public Licence ([project](https://www.siderolabs.com/talos-linux), [licence](https://github.com/siderolabs/talos/blob/main/LICENSE)).

What the free route needs: a container runtime. Docker Desktop is free for personal use, education, and businesses under 250 employees with under $10 million in revenue, and needs a paid subscription outside that ([licence terms](https://docs.docker.com/subscription-billing/desktop-license/)). Two free replacements exist if you would rather not depend on that: Colima, which is MIT licensed ([project](https://colima.run/)), and Rancher Desktop, Apache 2.0 ([project](https://rancherdesktop.io/)).

Where it falls short: a cluster on one machine cannot teach you what happens when a machine disappears, because there is only one. It also has no cloud load balancer, no cloud network, no cloud permissions model, and no managed upgrade to watch. Our reading: kind teaches the objects and the commands, which is most of the daily work, and stops exactly where the cloud begins.

## The cloud services sandbox

What the paid platforms sell: a real cloud account, with a real provider's services, a time limit and no bill. You follow the lab, the account resets, and the expensive mistake costs nothing.

| Platform          | What it costs, 15 Dec 2026                                                                                           | What the free part gives you                                |
| ----------------- | -------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------- |
| AWS Skill Builder | $29 a month or $449 a year for the individual subscription ([subscriptions](https://skillbuilder.aws/subscriptions)) | 900+ courses and learning plans on a free account           |
| Google Skills     | $29 a month for unlimited labs ([subscriptions](https://www.skills.google/subscriptions))                            | 35 credits a month on the free Starter plan                 |
| Microsoft Learn   | free, including the sandboxes inside its modules ([training](https://learn.microsoft.com/en-us/training/))           | the sandbox runs inside the lesson, not in your own account |

The real cloud accounts are the other route, and they are free for a while:

- **Amazon** gives a new account $100 immediately and up to $100 more for trying services, over six months; on the free plan the account closes itself after six months or when the credits run out, and you are not charged unless you move to a paid plan ([free tier](https://aws.amazon.com/free/)).
- **Google** gives a new billing account $300 of credit for 90 days ([free program](https://cloud.google.com/free/docs/free-cloud-features)).
- **Oracle** keeps a free allowance forever: two small AMD machines, and 2 Arm cores with 12 GB of memory ([always free](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm)). That allowance was halved in July 2026 from 4 cores and 24 GB, without an announcement ([InfoQ](https://www.infoq.com/news/2026/07/oracle-cloud-free-tier-limits/)).

The open source route emulates the services on your own machine:

- **LocalStack** runs a local copy of many Amazon services. The Hobby plan is free for non-commercial use and covers 30+ services; paid plans add services and permission testing ([pricing](https://www.localstack.cloud/pricing)). Since 23 March 2026 even the free plan needs an account and an access token ([release note](https://blog.localstack.cloud/localstack-single-image-next-steps/)).
- **Moto** is a Python library that fakes Amazon services inside your tests, Apache 2.0 ([project](https://github.com/getmoto/moto/)).
- **Azurite** is Microsoft's local storage emulator for Azure, and Google ships emulators for several of its services inside its command-line tools. Both were found, but their current documentation was not read in full, so treat that line as a pointer rather than a checked claim.

Where it falls short: an emulator is not the provider. Permissions, quotas, network rules and the bill all behave differently, and the bill is often the lesson. LocalStack's own paid tiers exist because the free one stops at 30+ services, out of the hundreds Amazon sells. And the open source pieces move: MinIO, the usual local stand-in for Amazon's object storage, is AGPL licensed and its public repository is no longer maintained, end-of-life since September 2025 ([project](https://github.com/minio/minio/)).

## Compute and the graphics card

What the paid platforms sell: a graphics card by the hour, and somebody else's electricity bill.

| Where              | Published rate, 15 Dec 2026                                                                              | In rupiah, at Rp18,440            |
| ------------------ | -------------------------------------------------------------------------------------------------------- | --------------------------------- |
| Vast.ai, RTX 3090  | from about $0.12 per hour ([pricing](https://vast.ai/pricing/gpu/RTX-3090))                              | about Rp2,200 an hour             |
| RunPod, RTX 4090   | $0.34 to $0.89 per hour depending on the pool ([pricing](https://www.runpod.io/pricing))                 | about Rp6,300 to Rp16,400 an hour |
| Google Colab, free | no published limit, and no guarantee of a GPU ([FAQ](https://research.google.com/colaboratory/faq.html)) | free, when one is available       |
| Kaggle, free       | 30 GPU hours a week, sometimes more ([docs](https://www.kaggle.com/docs/efficient-gpu-usage))            | free                              |

Buying the hardware instead, at prices seen in Indonesia on 15 Dec 2026:

| Part                  | What was seen                                                                                                                                                                                                       | Note                                                                                                                                              |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| RTX 3090, 24 GB, used | Rp12,000,000 to Rp20,500,000 in marketplace listings ([example](https://www.tokopedia.com/wielsbeke/zotac-rtx-3090-24g-trinity-1731495937625719922))                                                                | listings, not completed sales; an international resale median was about Rp30,000,000 ([tracker](https://www.pcprice.watch/search/RTX3090/ID/GPU)) |
| 64 GB of DDR5 memory  | Rp15,249,000 to Rp21,303,000 for a two-stick kit ([example](https://store.bandungit.com/product/team-t-create-expert-ddr5-64gb-2x32gb-6400mhz-dual-channel-white-ram))                                              | new, retail                                                                                                                                       |
| Electricity           | Rp1,444.70 per kWh for a 1,300 VA household in the fourth quarter of 2026 ([tariff](https://www.cnbcindonesia.com/news/20261214085312-4-793818/tarif-listrik-resmi-pelanggan-pln-per-kwh-berlaku-14-desember-2026)) | a 450-watt system under load is about Rp650 an hour                                                                                               |

The break-even, as arithmetic done here: a Rp15,000,000 card against Rp2,200 an hour of rental is about 6,800 hours. At ten hours a week that is thirteen years; at forty hours a week, three years and three months. Electricity is on top, and so is the rest of the machine.

The software on top is all free: Ollama (MIT, [project](https://github.com/ollama/ollama)), llama.cpp (MIT), vLLM for serving models (Apache 2.0, [project](https://github.com/vllm-project/vllm)), and PyTorch underneath.

Where it falls short: a consumer card is not a data-centre card. 24 GB of memory caps the size of the model you can hold, there is no fast link between several cards, and nothing about one card teaches you how a job is scheduled across eight. For learning how a model is served, a small model on a laptop's processor is enough, and it costs nothing.

## Guided hands-on workshops

What the paid platforms sell: an order to learn things in, something that checks your work, a badge at the end, and occasionally a person in the room.

The free routes, all checked on 15 Dec 2026:

- **AWS Workshops** are free and self-guided, and run in your own account; the Builder Center listed 212 of them ([workshops](https://builder.aws.com/build/workshops), [introduction](https://aws.amazon.com/blogs/training-and-certification/use-aws-workshops-to-accelerate-your-learning-of-aws/)).
- **Microsoft Learn** is free, and its modules contain a sandbox that needs no Azure account ([FAQ](https://learn.microsoft.com/en-us/training/support/faq)).
- **Google Skills** gives 35 credits a month on the free plan, which buys some labs and not others ([subscriptions](https://www.skills.google/subscriptions)).
- **Killercoda** runs free browser playgrounds, including a two-node Kubernetes cluster with 2 GB per node ([playground](https://killercoda.com/playgrounds/scenario/kubernetes)).
- **The Kubernetes documentation** has tutorials, and **Kubernetes the Hard Way** builds a cluster by hand, step by step, as a teaching exercise ([project](https://github.com/kelseyhightower/kubernetes-the-hard-way)). Its licence is Creative Commons non-commercial, so it is free to read rather than open source, and it expects a few cloud machines, which cost a little.

Where it falls short: nobody marks your work. A lab that grades you, a badge that means something to an employer, and a person who tells you what you got wrong are the parts you are actually paying for, and none of them has a free equivalent that is as good. Free labs also disappear: Play with Docker, the free browser playground many people learned containers in, is switched off as of 1 March 2026 ([notice](https://labs.play-with-docker.com/)).

## The room and the people

This is the part of the comparison the discussion was really about, and the one where the paid platforms are not the only answer.

- **The Recurse Center** is a programming retreat in New York, or online, that people attend for six or twelve weeks. It is free: no tuition, no fee, funded by companies that pay when they hire its alumni ([about](https://www.recurse.com/about), [not a bootcamp](https://www.recurse.com/not-a-bootcamp)). It is selective, it expects you to already know how to program, and being in New York is the version it recommends.
- **Open source programs** pay a stipend to work in public for a few months. Google Summer of Code paid $750 to $6,600 in 2026 depending on project size and country ([stipends](https://developers.google.com/open-source/gsoc/help/student-stipends)).
- **Local meetups, campus laboratories and hackathons** are the free version of the same thing: a room, other people, and a deadline. Their availability in Jakarta specifically was not checked for this note.

Our reading: what you cannot self-serve is a deadline, an audience, and someone who notices when you stop showing up. A subscription does not sell that either; a batch, a cohort or a meetup does. It is worth separating the two purchases in your head before deciding what to pay for.

## What the free routes do not replace

Being honest about the gaps, in the order they matter:

1. **The cloud itself.** Permissions, private networks, quotas, and the way a bill behaves are a large part of running systems, and no emulator teaches them. A free trial teaches them with a time limit and a card on file.
2. **A second machine.** A cluster on one laptop cannot fail a node. Two cheap servers, or one server and your laptop, can.
3. **Feedback.** No free route marks your work. If what you want is to be told what you got wrong, that is what the paid platforms and the retreats sell.
4. **Time.** Setting up kind, a local registry and a way in from the browser is an afternoon the first time. A managed lab is five minutes. Our reading: if an afternoon of your time costs more than a month of the subscription, the subscription is the cheaper purchase, and it is worth saying so plainly rather than treating free as always better.
5. **The room.** Covered above. Nothing self-hosted replaces it.

## Three setups by budget

All prices as read on 15 Dec 2026, converted at Rp18,440 per dollar.

| Setup            | What it costs                                                         | What it teaches                                                                           | What it misses                                               |
| ---------------- | --------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- | ------------------------------------------------------------ |
| Laptop only      | nothing                                                               | Kubernetes objects, containers, the command line, service wiring, tests against emulators | a failing machine, cloud permissions, a GPU, other people    |
| One small server | about Rp70,000 to Rp90,000 a month, or free within Oracle's allowance | a real remote cluster, two nodes if you add your laptop, a public address, backups        | cloud-specific services, scale, a GPU                        |
| Buy the hardware | Rp30,000,000 to Rp45,000,000 once, plus electricity                   | a permanent local lab, private data, models running without a quota, no bill anxiety      | scale, a data-centre card, a managed control plane, the room |

Our reading: the first row is where almost everyone should start, and it is the row the discussion undervalued. The second row is the one that buys the most learning per rupiah, because a second machine is what turns Kubernetes from an exercise into a system. The third row is worth it when the card has other uses, not when it exists to run a practice cluster that a free tool would run on the laptop you already own.

## Unverified

- **What a Skill Builder or Google Skills lab actually gives you.** Both publish the subscription price and a count of labs; neither published, on the pages read, how many labs a month or how long each one runs. The value of 35 Google credits is therefore unknown here.
- **Amazon's extended-support rate for older Kubernetes versions.** A secondary source quoted $0.60 per cluster per hour; the AWS page read did not state it, so it is not in the table.
- **How much memory a comfortable local cluster needs.** kind publishes no memory requirement, and minikube publishes a minimum rather than a recommendation. The claim that a 16 GB laptop is enough for a small cluster is our reading, not a documented figure.
- **Used graphics card prices.** The rupiah figures are live marketplace listings, not completed sales, and they vary by condition and seller. The international median comes from a resale tracker, which is a different market.
- **Whether Oracle's free allowance can actually be created from Jakarta.** Its documentation warns about capacity errors in a home region; whether that is a problem in the Indonesian region was not tested.
- **The electricity figure.** It assumes a 450-watt system at full load for the whole hour. Idle draw is lower, and a card that is training is rarely idle.
- **Recurse Center admissions.** The site states the retreat is free and can be attended online; acceptance rates, and what attending online from this time zone is like, were not checked.
- **Jakarta meetups and campus labs.** Named in the note as a category, not checked individually.
- **Azurite and the Google emulators.** Their current documentation was not read in full, so the note points at them without a price or feature claim.

## Sources

- Amazon, [AWS Skill Builder subscriptions](https://skillbuilder.aws/subscriptions), [AWS Free Tier](https://aws.amazon.com/free/), [Amazon EKS pricing](https://aws.amazon.com/eks/pricing/) and [FAQ](https://aws.amazon.com/eks/faqs/), [AWS Workshops](https://builder.aws.com/build/workshops) and [the introduction to them](https://aws.amazon.com/blogs/training-and-certification/use-aws-workshops-to-accelerate-your-learning-of-aws/)
- Google, [Google Skills subscriptions](https://www.skills.google/subscriptions), [Google Cloud free program](https://cloud.google.com/free/docs/free-cloud-features), [GKE pricing](https://cloud.google.com/kubernetes-engine/pricing), [Colab FAQ](https://research.google.com/colaboratory/faq.html)
- Microsoft, [Microsoft Learn](https://learn.microsoft.com/en-us/training/), [Learn FAQ](https://learn.microsoft.com/en-us/training/support/faq), [AKS pricing tiers](https://learn.microsoft.com/en-us/azure/aks/free-standard-pricing-tiers)
- DigitalOcean, [Kubernetes pricing](https://www.digitalocean.com/pricing/kubernetes); Akamai, [Linode Kubernetes Engine](https://www.linode.com/products/kubernetes/)
- Oracle, [Always Free resources](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm); InfoQ, [Oracle halves the Always Free Arm allowance](https://www.infoq.com/news/2026/07/oracle-cloud-free-tier-limits/)
- kind, [quick start](https://kind.sigs.k8s.io/docs/user/quick-start/); minikube, [start here](https://minikube.sigs.k8s.io/docs/start/); k3s, [requirements](https://docs.k3s.io/installation/requirements); [k0s](https://k0sproject.io/); Sidero Labs, [Talos Linux](https://www.siderolabs.com/talos-linux) and [its licence](https://github.com/siderolabs/talos/blob/main/LICENSE)
- Docker, [Docker Desktop licence agreement](https://docs.docker.com/subscription-billing/desktop-license/); [Colima](https://colima.run/); [Rancher Desktop](https://rancherdesktop.io/)
- LocalStack, [pricing](https://www.localstack.cloud/pricing) and [the move to a single image and an access token](https://blog.localstack.cloud/localstack-single-image-next-steps/); [Moto](https://github.com/getmoto/moto/); [MinIO](https://github.com/minio/minio/)
- Vast.ai, [RTX 3090 pricing](https://vast.ai/pricing/gpu/RTX-3090); RunPod, [GPU pricing](https://www.runpod.io/pricing); Kaggle, [efficient GPU usage](https://www.kaggle.com/docs/efficient-gpu-usage)
- [Tokopedia listing for a used RTX 3090](https://www.tokopedia.com/wielsbeke/zotac-rtx-3090-24g-trinity-1731495937625719922); [PCPrice.Watch](https://www.pcprice.watch/search/RTX3090/ID/GPU); [Bandung IT, 64 GB DDR5 kit](https://store.bandungit.com/product/team-t-create-expert-ddr5-64gb-2x32gb-6400mhz-dual-channel-white-ram); CNBC Indonesia, [PLN tariffs for the fourth quarter of 2026](https://www.cnbcindonesia.com/news/20261214085312-4-793818/tarif-listrik-resmi-pelanggan-pln-per-kwh-berlaku-14-desember-2026)
- [Ollama](https://github.com/ollama/ollama); [vLLM](https://github.com/vllm-project/vllm); [Killercoda playgrounds](https://killercoda.com/playgrounds); [Kubernetes the Hard Way](https://github.com/kelseyhightower/kubernetes-the-hard-way); [Play with Docker's shutdown notice](https://labs.play-with-docker.com/)
- Recurse Center, [about](https://www.recurse.com/about), [FAQ](https://www.recurse.com/faq), [not a bootcamp](https://www.recurse.com/not-a-bootcamp); Google, [Summer of Code stipends](https://developers.google.com/open-source/gsoc/help/student-stipends)
