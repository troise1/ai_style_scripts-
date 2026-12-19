# AI Style Scripts

## Pick the style

- Read `~/workspace/custom-skills/ai_style_scripts/references/styles.json` before choosing a style prompt.

- Match the user request to one style id in the JSON file.

- Ask for the subject and scene only when the request does not give enough detail to build a prompt.

## Build the prompt

- Run `/home/hatch/workspace/custom-skills/ai_style_scripts/scripts/get_style.py` with the style id when a ready prompt bundle helps.

- Put the subject action scene and shot size before the style prompt.

- Add the motion prompt only for video generation.

- Add the negative prompt and the style avoid terms when the target tool accepts negative prompts.

## Check the result

- Compare the output against the style prompt before calling it a match.

- Change one variable at a time when the style drifts.

- Say the prompt pack is original reusable wording when the user asks whether it came from the video author.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
