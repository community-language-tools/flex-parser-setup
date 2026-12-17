# Resources

Links checked on 2026-12-15. Online help may describe a newer FLEx version than yours.

## Official documentation

| Document | Use |
|---|---|
| [FieldWorks technical documents](https://software.sil.org/fieldworks/help/technical-documents/) | Starting point for manuals |
| *A Conceptual Introduction to Morphological Parsing* | Comes with FLEx: Help > Resources, or the folder `Helps\WW-ConceptualIntro` of the installation. The best explanation of both parsers |
| [Parsing words with HermitCrab](https://downloads.languagetechnology.org/fieldworks/Documentation/en/User_Interface/Menus/Parser/Parsing_words_%28HermitCrab%29.htm) | What HermitCrab needs |
| [Parsing words with XAmple](https://downloads.languagetechnology.org/fieldworks/Documentation/en/User_Interface/Menus/Parser/Parsing_words.htm) | What XAmple needs |
| [Parser parameters](https://downloads.languagetechnology.org/fieldworks/Documentation/en/User_Interface/Menus/Parser/About_parser_parameters.htm) | Limits and options of both |
| [FLEx conceptual model (PDF)](https://downloads.languagetechnology.org/fieldworks/Documentation/FLEx%209.1%20Conceptual%20Model.pdf) | How entries, allomorphs and analyses are connected |
| [FLEx Text Interlinear (PDF)](https://downloads.languagetechnology.org/fieldworks/Documentation/Technical%20Notes%20on%20FLEx%20Text%20Interlinear.pdf) | What an imported text keeps and loses |
| [Leipzig Glossing Rules](https://www.eva.mpg.de/lingua/resources/glossing-rules.php) | Conventions for interlinear glosses |

## Tools and source code

| Project | Use |
|---|---|
| [FLExTools MCP](https://pypi.org/project/flextools-mcp/) | Connects the agent to FLEx. Its source, linked there, has a parser guide and the 13-stage parsing workflow that this process follows |
| [HermitCrab in SIL.Machine](https://github.com/sillsdev/machine/tree/master/src/SIL.Machine.Morphology.HermitCrab) | The parser engine |
| [FieldWorks: GenerateHCConfig](https://github.com/sillsdev/FieldWorks/tree/main/Src/GenerateHCConfig) | Exports a FLEx grammar for HermitCrab |
| [FieldWorks parser conformance suite](https://github.com/sillsdev/fieldworks-parser-conformance) | Small test grammars with expected parses |
