# description for N1; chapters are filled from the build output
import sys
ch=open('/home/claude/q1/lout/chapters.txt').read().strip()
d=f"""On 28 December 2026, American jets bombed four warehouses in the port of Havana. Washington says they held attack drones. Cuba now admits that drones were made there, but says they were for defence and could not fly further than 10 km. This is the full picture: the drones, Article 51 of the UN Charter, the new US Congress, the money, the migrants, and one sentence Cuba was made to write down in 1901.

Both sides' best case, and no verdict. Facts as known on Saturday, 2 January 2027.

Chapters
{ch}

Which matters more: stopping a threat early, or keeping the rule that you may not strike first? Tell us in the comments, and please keep it civil.

Visit the channel: https://www.youtube.com/@UneasyHistoryDocs

Sources
- Strike, briefing and damage: CBS News, USNI News, Cuban government statements
- The plant and its drones: NPR, AP and Reuters on the tour of 1 January 2027; CBS News on the CIA's view, 30 December 2026
- Possible second strike: The Wall Street Journal, 1 January 2027
- New strikes on Iran: CBS News, NPR, Axios, 1 and 2 January 2027
- Article 51, "the threat was building" and the letter of law experts: CNN, TIME, The Hill; UN Charter (un.org)
- 1962 legal opinions: Lawfare; US State Department, Office of the Historian
- Polls: YouGov, 28 December 2026; Florida International University poll of Cuban Americans, September 2026
- War powers vote and Congress: The Hill; War Powers Resolution of 1973
- Economy: Cuban government figures reported by AFP, 18 December 2026
- World reactions: NPR, Axios; India's Ministry of External Affairs
- Platt Amendment: US National Archives; Cuban assembly vote of June 1901
Photos: NASA, US Air Force, US Navy and Library of Congress via Wikimedia Commons (public domain or CC0). Photos marked FILE PHOTO do not show this strike.

Stylized visual recreations; AI-assisted visuals and narration.
#cuba #geopolitics #uneasyhistory"""
open('/home/claude/q1/lout/N1_desc.txt','w').write(d);print(len(d))
