# Module 2 Session 2

*Generated: 2026-12-20 18:02 +0530*

## Similary between Sentences: ['this is the Sample Sentence', 'Each sentence is covereted']

tensor([[0.5086]])

## Similarity Search Examples

### Main Question: I love Rubiks cube 

 Search Questions: ["Rubik's cube has 6 sides.", 'Rubiks cube can be solved by logic', 'Muscle memory scramble into six solid colors']

0.649, Rubik's cube has 6 sides.

0.606, Rubiks cube can be solved by logic

0.127, Muscle memory scramble into six solid colors

## Using different embedders for Similarity Search Examples

### Main Question: I love Rubiks cube 

 Search Questions: ["Rubik's cube has 6 sides.", 'Rubiks cube can be solved by logic', 'Muscle memory scramble into six solid colors']

## embedder1: all-MiniLM-L6-v2

0.649, Rubik's cube has 6 sides.

0.606, Rubiks cube can be solved by logic

0.127, Muscle memory scramble into six solid colors

## embedder2: paraphrase-MiniLM-L3-v2

0.749, Rubik's cube has 6 sides.

0.646, Rubiks cube can be solved by logic

0.125, Muscle memory scramble into six solid colors

## Using Chunks

---

### Story 1

There was an old snake named Mandavishya who lived near a mountain. Due to his old age, he was unable to hunt frogs for food. He realized that hunting would make him weaker and that he would eventually die without food. He began thinking of an alternative way to survive. Mandavishya came up with an idea. He went to a nearby pond full of frogs and relaxed on its bank without attempting to hunt them. He deliberately behaved as though he had no interest in the frogs.

Initially, the frogs ran away when they saw Mandavishya. However, when they noticed that he was not hunting, they gradually gathered courage and approached him. One frog asked why he was not behaving like a normal snake and hunting frogs. Mandavishya pretended to be unfortunate. He claimed that he had accidentally bitten a Brahmin's son while searching for prey. According to his story, the Brahmin cursed him, declaring that he would henceforth have to serve frogs and survive on whatever they offered him. The snake claimed that he was willing to carry frogs on his back and give them rides.

When the news reached the king of frogs, he visited Mandavishya along with his ministers. After the snake assured them that he meant no harm, the king decided to ride on his back. The snake carried the frog king around the pond, entertaining him with different crawling styles. The ministers and other frogs also took turns riding on the snake. The frogs became delighted with their new experience and believed they had found a friendly snake who could provide entertainment.

The next morning, Mandavishya deliberately crawled slowly and pretended to be weak. The frog king noticed his unusual behaviour and asked what was wrong. The snake explained that he had become too weak to carry frogs because he had not eaten anything for a long time. He claimed that he needed food to regain his strength. The frog king consulted his ministers and decided to provide the snake with one frog every day so that he could remain strong enough to entertain them. This was exactly what Mandavishya had planned. He praised the frog king's kindness and continued giving the frogs rides.

From that day onwards, Mandavishya continued carrying frogs while eating one frog every day. He gradually regained his strength. Meanwhile, the frog population rapidly decreased. The frog king was so entertained and deceived by the snake that he failed to notice the disappearance of his fellow frogs. One day, a large black snake arrived at the pond. Surprised to see frogs riding on Mandavishya's back, he asked why a snake was carrying frogs when frogs were supposed to be their natural food. Mandavishya explained his strategy and revealed that he had discovered an easy way to obtain food.

Over time, Mandavishya continued eating frogs, including larger frogs, ministers, and the relatives of the frog king. Eventually, he ate the frog king himself. As a result, the entire frog population in the pond perished. The frog king's excessive trust in Mandavishya and inability to recognize the snake's real intentions led to the destruction of his kingdom. The story concludes with the moral: Beware of deception from all quarters, including your friends.


 **Question:** What was the name of the snake?

**Answer:** Based on the provided information, the name of the snake was Mandavishya.

---

### Story 2

At 11:42 PM, the last express train out of Secunderabad slowed to a crawl in the middle of an unlit stretch of track.

Rain tapped steadily against the scratched windowpane as Aarav looked up from his laptop.

Across the aisle, an elderly man in a tweed coat calmly folded his newspaper, even though the train wasn't due at a station for another twenty minutes.

With a heavy metallic hiss, the carriage doors slid open—revealing not empty tracks, but a pristine, brightly lit platform with a clock stuck at midnight.

Before Aarav could speak, the elderly man stood up, placed a small brass key on Aarav’s table, and stepped out into the mist.


 **Question:** What time did the express train begin to slow down?

**Answer:** Based on the provided information, the express train began to slow down at 11:42 PM.

---

### Story 3

Late one evening in a quiet Hyderabad bookshop, Meera discovered a dusty hardcover tucked behind the wooden shelves.

When she opened the cover, a handwritten postcard from 1984 slipped out and landed at her feet.

The postcard showed a sketch of Charminar alongside a cryptic message warning someone never to trust the clockmaker.

Curious, Meera turned the card over and noticed the recipient's address matched the exact building she was standing in.

Before she could read the signature at the bottom, the shop's front bell chimed and a man carrying a velvet watch box walked inside.


 **Question:** Where did Meera find the dusty hardcover book?

**Answer:** Based on the provided information, Meera found the dusty hardcover book tucked behind the wooden shelves in a quiet Hyderabad bookshop.


 **Question:** What fell out of the book when Meera opened it?

**Answer:** Based on the provided information, a handwritten postcard from 1984 fell out of the book when Meera opened it.


 **Question:** What landmark was sketched on the postcard, and what was the warning?

**Answer:** Based on the provided information, the landmark sketched on the postcard was the Charminar, and the warning was never to trust the clockmaker.


 **Question:** What surprising detail did Meera discover on the back of the postcard?

**Answer:** Based on the provided information, Meera discovered that the recipient's address on the back of the card matched the exact building she was standing in.


 **Question:** Who walked into the bookshop right before Meera could read the signature?

**Answer:** Based on the provided information, a man carrying a velvet watch box walked into the bookshop right before Meera could read the signature.

---

### Story 4

Ten minutes before the big client demo in HITEC City, Rohan noticed the staging server had suddenly stopped responding.

His teammate Priya quickly checked the deployment logs and spotted an unapproved configuration change pushed late the previous night.

Instead of panicking, Rohan rolled back the server to the previous stable build while Priya notified the product manager.

The dashboard flickered back to life just thirty seconds before the video call with the client began.

After a smooth presentation, the VP praised their calm teamwork and asked them to draft a new pre-demo checklist for the entire engineering team.


 **Question:** What problem did Rohan discover ten minutes before the client demo?

**Answer:** Based on the provided information, Rohan discovered that the staging server had suddenly stopped responding.


 **Question:** What did Priya find when she inspected the deployment logs?

**Answer:** Based on the provided information, Priya found an unapproved configuration change that had been pushed late the previous night.


 **Question:** How did Rohan and Priya divide the work to fix the issue?

**Answer:** Based on the provided information, Rohan and Priya divided the work as follows:

* **Priya** notified the product manager (and earlier, she checked the deployment logs to spot the unapproved configuration change).
* **Rohan** rolled back the server to the previous stable build instead of panicking.


 **Question:** How much time was left before the client call when the dashboard recovered?

**Answer:** Based on the information provided, there was **thirty seconds** left before the video call with the client when the dashboard flickered back to life.


 **Question:** What did the VP ask Rohan and Priya to create after the presentation?

**Answer:** Based on the provided information, the VP asked them to draft a new pre-demo checklist for the entire engineering team.

---

### Story 5

At 9:00 AM sharp, Vikram arrived at the Madhapur office expecting a routine Monday sprint planning meeting.

Instead, he found the entire backend team gathered around a whiteboard covered in red error alerts.

A critical payment microservice had started timing out right after the weekend database migration.

Vikram grabbed his coffee, opened his terminal, and began tailing the production logs to isolate the bottleneck.

Within five minutes, he noticed a missing database index was causing every transaction query to scan millions of rows.

Before applying a hotfix, he synced with Ananya, the QA lead, to verify the exact query plan on a replica instance.

Ananya ran a quick load test and confirmed that adding the composite index dropped response times from four seconds to twelve milliseconds.

Next, Vikram drafted a non-blocking index creation script so the live database wouldn't lock during peak morning traffic.

Their engineering manager approved the emergency change request after reviewing the rollback plan.

Vikram executed the migration script while the whole team watched the latency graphs on the main monitor.

Within two minutes, the red alert indicators turned green and queued transactions began clearing rapidly.

To prevent a repeat incident, Ananya added an automated query-performance check to their CI/CD pipeline.

Vikram documented the root cause and timeline in a clear post-mortem report before noon.

During the afternoon leadership sync, the CTO commended the team for resolving the outage without losing a single transaction.

By 5:30 PM, Vikram closed his laptop, relieved that a chaotic morning had turned into a solid engineering win.


 **Question:** What did Vikram expect when he arrived at the office at 9:00 AM?

**Answer:** Based on the provided information, Vikram expected a routine Monday sprint planning meeting when he arrived at the Madhapur office at 9:00 AM.


 **Question:** What did Vikram see when he walked up to the backend team's whiteboard?

**Answer:** Based on the provided information, there is no mention of Vikram walking up to the backend team's whiteboard or what he saw there.


 **Question:** When did the payment microservice start timing out?

**Answer:** Based on the provided information, the payment microservice started timing out **right after the weekend database migration**.


 **Question:** How did Vikram begin investigating the bottleneck?

**Answer:** Based on the provided information, Vikram began investigating the bottleneck by grabbing his coffee, opening his terminal, and tailing the production logs.


 **Question:** What root cause did Vikram find in the production logs?

**Answer:** Based on the provided information, there is no mention of the specific root cause that Vikram found in the production logs. The text only states that he "documented the root cause and timeline in a clear post-mortem report," but it does not specify what the root cause actually was.

---

### Story 6

On a quiet Wednesday morning in Gachibowli, DevOps engineer Sneha opened the cloud billing dashboard for her weekly review.

She nearly spilled her tea when she saw the daily compute spend had jumped by four hundred percent overnight.

Digging into the cost explorer, Sneha traced the surge to an auto-scaling group running GPU instances in a secondary region.

She immediately pinged Karthik, the data pipeline owner, to check if a scheduled model-training job had gone rogue.

Karthik inspected the cluster logs and discovered a background retry worker stuck in an infinite loop on a corrupted input file.

Every time the worker crashed, the auto-scaler spun up two fresh instances to handle the growing queue depth.

To stop the financial bleed right away, Karthik paused the message queue and scaled the cluster capacity down to zero.

Sneha verified on the live metrics panel that instance provisioning halted within sixty seconds.

Together, they added a dead-letter queue so poison messages would be isolated after three failed attempts.

Karthik also patched the worker script to validate file headers before allocating heavy GPU memory.

They tested the updated pipeline on a staging bucket containing both valid and corrupted datasets.

Once the tests passed, Sneha safely re-enabled the production queue and monitored resource utilization for an hour.

She then configured automated billing alerts set to trigger whenever hourly spend exceeded twenty percent above baseline.

Later that afternoon, Sneha shared a concise cost-optimization summary with the finance and engineering leads.

Her quick catch saved the department thousands of dollars before the monthly billing cycle closed.


 **Question:** What sudden change did Sneha notice in the cloud billing dashboard?

**Answer:** Based on the provided information, Sneha traced a **surge** in costs to an auto-scaling group running GPU instances in a secondary region.

