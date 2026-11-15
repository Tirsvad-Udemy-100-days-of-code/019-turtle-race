[English](Home) · **Dansk** · [Bahasa Melayu](Home-ms)

# Turtle Race

Et skildpaddevæddeløb: spil på en farve og se seks skildpadder løbe.

## Hvad er det?

Dag 19 af Udemy-kurset *100 Days of Code: The Complete Python Pro Bootcamp* om skildpaddeløb. Et vindue på 500 gange 400 åbner og beder om dit bet: farven på den skildpadde, du tror vinder (red, orange, yellow, green, blue eller purple). Seks skildpadder stiller op på startlinjen og løber. I hver runde flytter hver skildpadde sig en tilfældig afstand på 0 til 10 skridt, og den første skildpadde, der passerer mållinjen (x = 230), vinder. Terminalen fortæller derefter, hvem der vandt, og om dit bet var rigtigt. Forelæsningernes navne er bevaret, hvor de findes (`screen`, `user_bet`, `all_turtles`, `new_turtle` og `is_race_on`).

## Hvad øvelsen lærer dig

- At bede om input i skildpaddevinduet og normalisere svaret
- At oprette flere skildpadder i en løkke og gemme dem i en liste
- At flytte hver skildpadde en tilfældig afstand med `random.randint`
- At finde mållinjen ud fra x-koordinaten og afgøre, hvem der vinder
- At teste spillets regler med falske skærme og skildpadder og en tilfældighedsgenerator med fast frø, så der ikke åbner et vindue

## Hvad det gør

- Et bet på en af seks farver; mellemrum og store eller små bogstaver er ligegyldige
- Seks skildpadder på en startlinje, der løber i runder på 0 til 10 skridt hver
- En besked, der navngiver vinderen og siger, om dit bet vandt
- Intet løb starter, hvis du afbryder spørgsmålet eller skriver en farve, der ikke er på listen
- Ingen afhængigheder ved kørsel ud over Pythons standardbibliotek

## Videre

- [Kom godt i gang](Getting-Started-da)
- [Projektdokumenter](Project-Documents-da)
