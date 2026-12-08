#!/usr/bin/env python3
"""Genera las fichas 39 (Outlander), 40 (La Lambada), 41 (Yesterday) y 42 (Country Roads) con doble tonalidad."""
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

SONGS = [
    {
        "filename": "CANCION_39_THE_SKYE_BOAT_SONG_OUTLANDER.html",
        "num": "39",
        "icon": "🏴󠁧󠁢󠁳󠁣󠁴󠁿",
        "title": "The Skye Boat Song (Outlander)",
        "artist": "Bear McCreary / Tradicional Escocesa",
        "url": "https://www.cifraclub.com/bear-mccreary/the-skye-boat-song/",
        "key_a_label": "🎵 Tono D (Original)",
        "key_b_label": "🎹 Tono C (Atril)",
        "styles": [
            ("043", "🏴󠁧󠁢󠁳󠁣󠁴󠁿 043 Celtic Bld", True),
            ("154", "✨ 154 New Age", False),
            ("054", "🌊 054 Slow Waltz1", False),
        ],
        "sounds": [
            ("114", "🎵 114 Whistels", True),
            ("115", "🎵 115", False),
            ("117", "🎵 117", False),
            ("048", "🎻 048 Solo Violin", False),
            ("107", "🪈 107 Flute", False),
            ("061", "🎻 061 The Strings", False),
            ("064", "🎻 064 Strings", False),
            ("066", "🎻 066 Oct.Strings", False),
            ("029", "🎵 029 Harmonica", False),
            ("095", "🎺 095 Horns&amp;Ens.", False),
        ],
        "score_a": """<span class="chord" style="color:#fbbf24;">[INTRO &amp; ESTRIBILLO 1] (🎵 M.D.: Re · Mi)</span>
<span class="chord">D</span>        <span class="chord">Bm</span>      <span class="chord">Em</span>       <span class="chord">A</span>
Sing me a song of a lass that is gone
<span class="chord">D</span>         <span class="chord">G</span>      <span class="chord">D</span>    <span class="chord">A</span>
Say, could that lass be I?
<span class="chord">D</span>        <span class="chord">Bm</span>       <span class="chord">Em</span>       <span class="chord">A</span>
Merry of soul, she sailed on a day
<span class="chord">D</span>        <span class="chord">G</span>       <span class="chord">D</span>
Over the sea to Skye

<span class="chord" style="color:#fbbf24;">[ESTROFA 1] (🎵 M.D.: Si · Do#)</span>
<span class="chord">Bm</span>                <span class="chord">Em</span>           <span class="chord">Bm</span>       <span class="chord">G</span>      <span class="chord">Bm</span>
Billow and breeze, islands and seas, mountains of rain and sun
<span class="chord">Bm</span>                  <span class="chord">Em</span>           <span class="chord">Bm</span>       <span class="chord">G</span>      <span class="chord">Bm</span>    <span class="chord">A</span>
All that was good, all that was fair, all that was me is gone

<span class="chord" style="color:#fbbf24;">[ESTRIBILLO 2] (🎵 M.D.: Re · Mi)</span>
<span class="chord">D</span>        <span class="chord">Bm</span>      <span class="chord">Em</span>       <span class="chord">A</span>
Sing me a song of a lass that is gone
<span class="chord">D</span>         <span class="chord">G</span>      <span class="chord">D</span>    <span class="chord">A</span>
Say, could that lass be I?
<span class="chord">D</span>        <span class="chord">Bm</span>       <span class="chord">Em</span>       <span class="chord">A</span>
Merry of soul, she sailed on a day
<span class="chord">D</span>        <span class="chord">G</span>       <span class="chord">D</span>
Over the sea to Skye

<span class="chord" style="color:#fbbf24;">[ESTROFA 2] (🎵 M.D.: Si · Do#)</span>
<span class="chord">Bm</span>               <span class="chord">Em</span>         <span class="chord">Bm</span>       <span class="chord">G</span>       <span class="chord">Bm</span>
Mull was astern, Rum on the port, Eigg on the starboard bow
<span class="chord">Bm</span>                 <span class="chord">Em</span>           <span class="chord">Bm</span>        <span class="chord">G</span>       <span class="chord">Bm</span>   <span class="chord">A</span>
Glory of youth glowed in her soul, where is that glory now?""",
        "score_b": """<span class="chord" style="color:#fbbf24;">[INTRO &amp; ESTRIBILLO 1] (🎵 M.D.: Do · Re)</span>
<span class="chord">C</span>        <span class="chord">Am</span>      <span class="chord">Dm</span>       <span class="chord">G</span>
Sing me a song of a lass that is gone
<span class="chord">C</span>         <span class="chord">F</span>      <span class="chord">C</span>    <span class="chord">G</span>
Say, could that lass be I?
<span class="chord">C</span>        <span class="chord">Am</span>       <span class="chord">Dm</span>       <span class="chord">G</span>
Merry of soul, she sailed on a day
<span class="chord">C</span>        <span class="chord">F</span>       <span class="chord">C</span>
Over the sea to Skye

<span class="chord" style="color:#fbbf24;">[ESTROFA 1] (🎵 M.D.: La · Si)</span>
<span class="chord">Am</span>                <span class="chord">Dm</span>           <span class="chord">Am</span>       <span class="chord">F</span>      <span class="chord">Am</span>
Billow and breeze, islands and seas, mountains of rain and sun
<span class="chord">Am</span>                  <span class="chord">Dm</span>           <span class="chord">Am</span>       <span class="chord">F</span>      <span class="chord">Am</span>    <span class="chord">G</span>
All that was good, all that was fair, all that was me is gone

<span class="chord" style="color:#fbbf24;">[ESTRIBILLO 2] (🎵 M.D.: Do · Re)</span>
<span class="chord">C</span>        <span class="chord">Am</span>      <span class="chord">Dm</span>       <span class="chord">G</span>
Sing me a song of a lass that is gone
<span class="chord">C</span>         <span class="chord">F</span>      <span class="chord">C</span>    <span class="chord">G</span>
Say, could that lass be I?
<span class="chord">C</span>        <span class="chord">Am</span>       <span class="chord">Dm</span>       <span class="chord">G</span>
Merry of soul, she sailed on a day
<span class="chord">C</span>        <span class="chord">F</span>       <span class="chord">C</span>
Over the sea to Skye

<span class="chord" style="color:#fbbf24;">[ESTROFA 2] (🎵 M.D.: La · Si)</span>
<span class="chord">Am</span>               <span class="chord">Dm</span>         <span class="chord">Am</span>       <span class="chord">F</span>       <span class="chord">Am</span>
Mull was astern, Rum on the port, Eigg on the starboard bow
<span class="chord">Am</span>                 <span class="chord">Dm</span>           <span class="chord">Am</span>        <span class="chord">F</span>       <span class="chord">Am</span>   <span class="chord">G</span>
Glory of youth glowed in her soul, where is that glory now?""",
    },
    {
        "filename": "CANCION_40_LA_LAMBADA.html",
        "num": "40",
        "icon": "🌴",
        "title": "La Lambada",
        "artist": "Kaoma",
        "url": "https://www.cifraclub.com/kaoma/la-lambada/",
        "key_a_label": "🎵 Tono D (Dm Original)",
        "key_b_label": "🎹 Tono C (Am · keyShape=3)",
        "styles": [
            ("171", "💃 171 ChaCha Funk", True),
            ("172", "🥁 172 Latin Rock", False),
            ("174", "🌴 174 Beguine 1", False),
        ],
        "sounds": [
            ("091", "🪗 091 Grd.Accordion", True),
            ("029", "🎵 029 Harmonica", False),
            ("101", "🎷 101 Tenor Sax", False),
            ("061", "🎻 061 The Strings", False),
            ("001", "🎹 001 Grand Piano", False),
            ("095", "🎺 095 Horns&amp;Ens.", False),
        ],
        "score_a": """<span class="chord" style="color:#fbbf24;">[ESTRIBILLO] (🎵 M.D.: La · Sol)</span>
<span class="chord">Dm</span>                  <span class="chord">Bb</span>
Chorando se foi quem um dia só me fez chorar
<span class="chord">C</span>              <span class="chord">F</span>    <span class="chord">C</span>       <span class="chord">Dm</span>
Chorando se foi quem um dia só me fez chorar
<span class="chord">Dm</span>               <span class="chord">Bb</span>
Chorando estará ao lembrar de um amor
<span class="chord">C</span>              <span class="chord">F</span>    <span class="chord">C</span>       <span class="chord">Dm</span>   <span class="chord">A7</span>
Que um dia não soube cuidar

<span class="chord" style="color:#fbbf24;">[ESTROFA 1] (🎵 M.D.: Fa · Mi)</span>
<span class="chord">Dm</span>                 <span class="chord">Bb</span>
A recordação vai estar com ele aonde for
<span class="chord">C</span>                  <span class="chord">F</span>    <span class="chord">C</span>    <span class="chord">Dm</span>
A recordação vai estar pra sempre aonde for
<span class="chord">Dm</span>                <span class="chord">Bb</span>
Dança, sol e mar, guardarei no olhar
<span class="chord">C</span>             <span class="chord">F</span>     <span class="chord">C</span>     <span class="chord">Dm</span>
O amor faz perder e encontrar

<span class="chord" style="color:#fbbf24;">[PUENTE / FINAL] (🎵 M.D.: La · Sib)</span>
<span class="chord">Gm</span>               <span class="chord">C</span>          <span class="chord">F</span>          <span class="chord">Dm</span>
Lambando estarei ao lembrar que este amor
<span class="chord">Gm</span>          <span class="chord">A7</span>         <span class="chord">Dm</span>
Por um dia, um instante foi rei""",
        "score_b": """<span class="chord" style="color:#fbbf24;">[ESTRIBILLO] (🎵 M.D.: Mi · Re)</span>
<span class="chord">Am</span>                  <span class="chord">F</span>
Chorando se foi quem um dia só me fez chorar
<span class="chord">G</span>              <span class="chord">C</span>    <span class="chord">G</span>       <span class="chord">Am</span>
Chorando se foi quem um dia só me fez chorar
<span class="chord">Am</span>               <span class="chord">F</span>
Chorando estará ao lembrar de um amor
<span class="chord">G</span>              <span class="chord">C</span>    <span class="chord">G</span>       <span class="chord">Am</span>   <span class="chord">E7</span>
Que um dia não soube cuidar

<span class="chord" style="color:#fbbf24;">[ESTROFA 1] (🎵 M.D.: Do · Si)</span>
<span class="chord">Am</span>                 <span class="chord">F</span>
A recordação vai estar com ele aonde for
<span class="chord">G</span>                  <span class="chord">C</span>    <span class="chord">G</span>    <span class="chord">Am</span>
A recordação vai estar pra sempre aonde for
<span class="chord">Am</span>                <span class="chord">F</span>
Dança, sol e mar, guardarei no olhar
<span class="chord">G</span>             <span class="chord">C</span>     <span class="chord">G</span>     <span class="chord">Am</span>
O amor faz perder e encontrar

<span class="chord" style="color:#fbbf24;">[PUENTE / FINAL] (🎵 M.D.: Mi · Fa)</span>
<span class="chord">Dm</span>               <span class="chord">G</span>          <span class="chord">C</span>          <span class="chord">Am</span>
Lambando estarei ao lembrar que este amor
<span class="chord">Dm</span>          <span class="chord">E7</span>         <span class="chord">Am</span>
Por um dia, um instante foi rei""",
    },
    {
        "filename": "CANCION_41_YESTERDAY.html",
        "num": "41",
        "icon": "🎸",
        "title": "Yesterday",
        "artist": "The Beatles",
        "url": "https://www.cifraclub.com/the-beatles/yesterday/",
        "key_a_label": "🎵 Tono F (Original)",
        "key_b_label": "🎹 Tono C (keyShape=3)",
        "styles": [
            ("041", "❤️ 041 Love Ballad", True),
            ("052", "🎸 052 Unpl.SlRock", False),
            ("023", "🌙 023 Slow Ballad", False),
        ],
        "sounds": [
            ("051", "🎸 051 Aco.Guitar", True),
            ("061", "🎻 061 The Strings", False),
            ("066", "🎻 066 Oct.Strings", False),
            ("048", "🎻 048 Solo Violin", False),
            ("001", "🎹 001 Grand Piano", False),
            ("029", "🎵 029 Harmonica", False),
        ],
        "score_a": """<span class="chord" style="color:#fbbf24;">[ESTROFA 1] (🎵 M.D.: Sol · Fa)</span>
<span class="chord">F</span>         <span class="chord">Em7</span>             <span class="chord">A7</span>              <span class="chord">Dm</span>   <span class="chord">Dm/C</span>
Yesterday, all my troubles seemed so far away
<span class="chord">Bb</span>               <span class="chord">C7</span>               <span class="chord">F</span>
Now it looks as though they're here to stay
<span class="chord">C/E</span>  <span class="chord">Dm</span>  <span class="chord">G7</span>    <span class="chord">Bb</span>    <span class="chord">F</span>
Oh, I believe in yesterday

<span class="chord" style="color:#fbbf24;">[ESTROFA 2] (🎵 M.D.: Sol · Fa)</span>
<span class="chord">F</span>        <span class="chord">Em7</span>           <span class="chord">A7</span>               <span class="chord">Dm</span>   <span class="chord">Dm/C</span>
Suddenly, I'm not half the man I used to be
<span class="chord">Bb</span>                <span class="chord">C7</span>              <span class="chord">F</span>
There's a shadow hanging over me
<span class="chord">C/E</span> <span class="chord">Dm</span>  <span class="chord">G7</span>   <span class="chord">Bb</span>     <span class="chord">F</span>
Oh, yesterday came suddenly

<span class="chord" style="color:#fbbf24;">[PUENTE] (🎵 M.D.: La · La)</span>
<span class="chord">Em7</span>  <span class="chord">A7</span>      <span class="chord">Dm</span>     <span class="chord">C</span>    <span class="chord">Bb</span>   <span class="chord">C7</span>          <span class="chord">F</span>
Why  she had to go I don't know, she wouldn't say
<span class="chord">Em7</span>  <span class="chord">A7</span>        <span class="chord">Dm</span>    <span class="chord">C</span>     <span class="chord">Bb</span>     <span class="chord">C7</span>        <span class="chord">F</span>
I   said something wrong, now I long for yesterday""",
        "score_b": """<span class="chord" style="color:#fbbf24;">[ESTROFA 1] (🎵 M.D.: Re · Do)</span>
<span class="chord">C</span>         <span class="chord">Bm7</span>             <span class="chord">E7</span>              <span class="chord">Am</span>   <span class="chord">Am/G</span>
Yesterday, all my troubles seemed so far away
<span class="chord">F</span>                <span class="chord">G7</span>               <span class="chord">C</span>
Now it looks as though they're here to stay
<span class="chord">G/B</span>  <span class="chord">Am</span>  <span class="chord">D7</span>    <span class="chord">F</span>     <span class="chord">C</span>
Oh, I believe in yesterday

<span class="chord" style="color:#fbbf24;">[ESTROFA 2] (🎵 M.D.: Re · Do)</span>
<span class="chord">C</span>        <span class="chord">Bm7</span>           <span class="chord">E7</span>               <span class="chord">Am</span>   <span class="chord">Am/G</span>
Suddenly, I'm not half the man I used to be
<span class="chord">F</span>                 <span class="chord">G7</span>              <span class="chord">C</span>
There's a shadow hanging over me
<span class="chord">G/B</span> <span class="chord">Am</span>  <span class="chord">D7</span>   <span class="chord">F</span>      <span class="chord">C</span>
Oh, yesterday came suddenly

<span class="chord" style="color:#fbbf24;">[PUENTE] (🎵 M.D.: Mi · Mi)</span>
<span class="chord">Bm7</span>  <span class="chord">E7</span>      <span class="chord">Am</span>     <span class="chord">G</span>    <span class="chord">F</span>    <span class="chord">G7</span>          <span class="chord">C</span>
Why  she had to go I don't know, she wouldn't say
<span class="chord">Bm7</span>  <span class="chord">E7</span>        <span class="chord">Am</span>    <span class="chord">G</span>     <span class="chord">F</span>      <span class="chord">G7</span>        <span class="chord">C</span>
I   said something wrong, now I long for yesterday""",
    },
    {
        "filename": "CANCION_42_COUNTRY_ROADS.html",
        "num": "42",
        "icon": "🤠",
        "title": "Take Me Home, Country Roads",
        "artist": "John Denver",
        "url": "https://www.cifraclub.com/john-denver/take-me-home-country-roads/",
        "key_a_label": "🎵 Tono A (Original)",
        "key_b_label": "🎹 Tono C (keyShape=3)",
        "styles": [
            ("093", "🤠 093 Pop Shuffle", True),
            ("042", "🎸 042 NaturalBeat", False),
            ("012", "🎵 012 LightRock 1", False),
        ],
        "sounds": [
            ("051", "🎸 051 Aco.Guitar", True),
            ("029", "🎵 029 Harmonica", False),
            ("048", "🎻 048 Solo Violin", False),
            ("001", "🎹 001 Grand Piano", False),
            ("061", "🎻 061 The Strings", False),
            ("091", "🪗 091 Grd.Accordion", False),
        ],
        "score_a": """<span class="chord" style="color:#fbbf24;">[ESTROFA 1] (🎵 M.D.: Fa# · La)</span>
<span class="chord">A</span>                 <span class="chord">F#m</span>
Almost heaven, West Virginia
<span class="chord">E</span>                    <span class="chord">D</span>           <span class="chord">A</span>
Blue Ridge Mountains, Shenandoah River
<span class="chord">A</span>                   <span class="chord">F#m</span>
Life is old there, older than the trees
<span class="chord">E</span>                       <span class="chord">D</span>              <span class="chord">A</span>
Younger than the mountains, growin' like a breeze

<span class="chord" style="color:#fbbf24;">[ESTRIBILLO] (🎵 M.D.: La · Si)</span>
<span class="chord">A</span>              <span class="chord">E</span>
Country roads, take me home
<span class="chord">F#m</span>          <span class="chord">D</span>
To the place I belong
<span class="chord">A</span>             <span class="chord">E</span>
West Virginia, mountain mama
<span class="chord">D</span>              <span class="chord">A</span>
Take me home, country roads

<span class="chord" style="color:#fbbf24;">[PUENTE] (🎵 M.D.: Do# · Re)</span>
<span class="chord">F#m</span>        <span class="chord">E</span>              <span class="chord">A</span>
I hear her voice in the mornin' hour she calls me
<span class="chord">D</span>          <span class="chord">A</span>             <span class="chord">E</span>        <span class="chord">E7</span>
The radio reminds me of my home far away""",
        "score_b": """<span class="chord" style="color:#fbbf24;">[ESTROFA 1] (🎵 M.D.: La · Do)</span>
<span class="chord">C</span>                 <span class="chord">Am</span>
Almost heaven, West Virginia
<span class="chord">G</span>                    <span class="chord">F</span>           <span class="chord">C</span>
Blue Ridge Mountains, Shenandoah River
<span class="chord">C</span>                   <span class="chord">Am</span>
Life is old there, older than the trees
<span class="chord">G</span>                       <span class="chord">F</span>              <span class="chord">C</span>
Younger than the mountains, growin' like a breeze

<span class="chord" style="color:#fbbf24;">[ESTRIBILLO] (🎵 M.D.: Do · Re)</span>
<span class="chord">C</span>              <span class="chord">G</span>
Country roads, take me home
<span class="chord">Am</span>           <span class="chord">F</span>
To the place I belong
<span class="chord">C</span>             <span class="chord">G</span>
West Virginia, mountain mama
<span class="chord">F</span>              <span class="chord">C</span>
Take me home, country roads

<span class="chord" style="color:#fbbf24;">[PUENTE] (🎵 M.D.: Mi · Fa)</span>
<span class="chord">Am</span>         <span class="chord">G</span>              <span class="chord">C</span>
I hear her voice in the mornin' hour she calls me
<span class="chord">F</span>          <span class="chord">C</span>             <span class="chord">G</span>        <span class="chord">G7</span>
The radio reminds me of my home far away""",
    },
    {
        "filename": "CANCION_43_MY_LOVE.html",
        "num": "43",
        "icon": "💛",
        "title": "My Love",
        "artist": "Paul McCartney & Wings",
        "url": "https://www.cifraclub.com/paul-mccartney/my-love/",
        "key_a_label": "🎵 Tono F (Original)",
        "key_b_label": "🎹 Tono C (keyShape=3)",
        "styles": [
            ("041", "❤️ 041 Love Ballad", True),
            ("023", "🌙 023 Slow Ballad", False),
            ("051", "🎸 051 Slow Rock 2", False),
        ],
        "sounds": [
            ("001", "🎹 001 Grand Piano", True),
            ("061", "🎻 061 The Strings", False),
            ("066", "🎻 066 Oct.Strings", False),
            ("051", "🎸 051 Aco.Guitar", False),
            ("029", "🎵 029 Harmonica", False),
            ("101", "🎷 101 Tenor Sax", False),
        ],
        "score_a": """<span class="chord" style="color:#fbbf24;">[VERSO 1] (🎵 M.D.: La · Fa)</span>
<span class="chord">Bb7M</span>
And when I go away
<span class="chord">Am7</span>
I know my heart can stay with my love
<span class="chord">D7(9)</span>   <span class="chord">D9/C</span>
It's understood
<span class="chord">Bb7M</span>   <span class="chord">F/A</span>   <span class="chord">Gm7</span>
It's in the hands of my love
<span class="chord">Am7</span>   <span class="chord">Bb7M</span>   <span class="chord">Bm7(b5)</span>
And my love does it goooood
<span class="chord">F</span>          <span class="chord">Gm7</span>   <span class="chord">F/A</span>      <span class="chord">Bb7M</span>  <span class="chord">F</span>
Wo-wo-wo-wo, wo-wo-wo-wo, my love does it good

<span class="chord" style="color:#fbbf24;">[VERSO 2] (🎵 M.D.: La · Fa)</span>
<span class="chord">Bb7M</span>
And when the cupboard's bare
<span class="chord">Am7</span>
I'll still find something there with my love
<span class="chord">D7(9)</span>   <span class="chord">D9/C</span>
It's understood
<span class="chord">Bb7M</span>   <span class="chord">F/A</span>   <span class="chord">Gm7</span>
It's everywhere with my love
<span class="chord">Am7</span>   <span class="chord">Bb7M</span>   <span class="chord">Bm7(b5)</span>
My love does it goooood
<span class="chord">F</span>          <span class="chord">Gm7</span>   <span class="chord">F/A</span>      <span class="chord">Bb7M</span>  <span class="chord">F</span>
Wo-wo-wo-wo, wo-wo-wo-wo, my love does it good

<span class="chord" style="color:#fbbf24;">[ESTRIBILLO] (🎵 M.D.: Sol · La)</span>
<span class="chord">Gm7</span>   <span class="chord">Gm7/F</span>   <span class="chord">C7/E</span>   <span class="chord">F</span>
Oh wo! I love, oh wo! My love
<span class="chord">A7(5+)</span>   <span class="chord">Bb7M</span>   <span class="chord">C7</span>   <span class="chord">F</span>
Only my love holds the other key, to me
<span class="chord">A7(5+)</span>   <span class="chord">Gm7</span>   <span class="chord">Gm7/F</span>   <span class="chord">C7/E</span>   <span class="chord">F</span>   <span class="chord">F5+</span>
Oh wo! My love, oh wo! My love
<span class="chord">Bb7M</span>   <span class="chord">C7</span>   <span class="chord">F</span>
Only my love does it good to me""",
        "score_b": """<span class="chord" style="color:#fbbf24;">[VERSO 1] (🎵 M.D.: Mi · Do)</span>
<span class="chord">F7M</span>
And when I go away
<span class="chord">Em7</span>
I know my heart can stay with my love
<span class="chord">A7(9)</span>   <span class="chord">A9/G</span>
It's understood
<span class="chord">F7M</span>    <span class="chord">C/E</span>   <span class="chord">Dm7</span>
It's in the hands of my love
<span class="chord">Em7</span>   <span class="chord">F7M</span>    <span class="chord">F#m7(b5)</span>
And my love does it goooood
<span class="chord">C</span>          <span class="chord">Dm7</span>   <span class="chord">C/E</span>      <span class="chord">F7M</span>   <span class="chord">C</span>
Wo-wo-wo-wo, wo-wo-wo-wo, my love does it good

<span class="chord" style="color:#fbbf24;">[VERSO 2] (🎵 M.D.: Mi · Do)</span>
<span class="chord">F7M</span>
And when the cupboard's bare
<span class="chord">Em7</span>
I'll still find something there with my love
<span class="chord">A7(9)</span>   <span class="chord">A9/G</span>
It's understood
<span class="chord">F7M</span>    <span class="chord">C/E</span>   <span class="chord">Dm7</span>
It's everywhere with my love
<span class="chord">Em7</span>   <span class="chord">F7M</span>    <span class="chord">F#m7(b5)</span>
My love does it goooood
<span class="chord">C</span>          <span class="chord">Dm7</span>   <span class="chord">C/E</span>      <span class="chord">F7M</span>   <span class="chord">C</span>
Wo-wo-wo-wo, wo-wo-wo-wo, my love does it good

<span class="chord" style="color:#fbbf24;">[ESTRIBILLO] (🎵 M.D.: Re · Mi)</span>
<span class="chord">Dm7</span>   <span class="chord">Dm7/C</span>   <span class="chord">G7/B</span>   <span class="chord">C</span>
Oh wo! I love, oh wo! My love
<span class="chord">E7(5+)</span>   <span class="chord">F7M</span>    <span class="chord">G7</span>   <span class="chord">C</span>
Only my love holds the other key, to me
<span class="chord">E7(5+)</span>   <span class="chord">Dm7</span>   <span class="chord">Dm7/C</span>   <span class="chord">G7/B</span>   <span class="chord">C</span>   <span class="chord">C5+</span>
Oh wo! My love, oh wo! My love
<span class="chord">F7M</span>    <span class="chord">G7</span>   <span class="chord">C</span>
Only my love does it good to me""",
    },
    {
        "filename": "CANCION_44_ALONE_AGAIN.html",
        "num": "44",
        "icon": "🎹",
        "title": "Alone Again (Naturally)",
        "artist": "Gilbert O'Sullivan",
        "url": "https://www.cifraclub.com/gilbert/alone-again/",
        "key_a_label": "🎵 Tono D (Solo)",
        "key_b_label": "",
        "styles": [
            ("042", "🎸 042 NaturalBeat", True),
            ("041", "❤️ 041 Love Ballad", False),
            ("012", "🎵 012 LightRock 1", False),
        ],
        "sounds": [
            ("001", "🎹 001 Grand Piano", True),
            ("061", "🎻 061 The Strings", False),
            ("066", "🎻 066 Oct.Strings", False),
            ("051", "🎸 051 Aco.Guitar", False),
            ("029", "🎵 029 Harmonica", False),
            ("048", "🎻 048 Solo Violin", False),
        ],
        "score_a": """<span class="chord" style="color:#fbbf24;">[VERSO 1] (🎵 M.D.: Fa# · Sol)</span>
<span class="chord">D7M</span>                  <span class="chord">D6</span>
In a little while from now
<span class="chord">F#m</span>                      <span class="chord">F#7(11)</span>
If I'm not feeling any less sour
<span class="chord">Am</span>                      <span class="chord">Am7</span>
I promise myself to treat myself
<span class="chord">F#m7(b5)</span>               <span class="chord">B7(b9)</span>
And visit a nearby tower
<span class="chord">Em</span>                <span class="chord">Em7(b5)</span>
And climbing to the top, will throw myself off
<span class="chord">A7</span>                           <span class="chord">D</span>
In an effort to make it clear to whoever what it's like when you're shattered
<span class="chord">Em</span>                  <span class="chord">A7</span>              <span class="chord">D</span>
Left standing in the lurch at a church · Alone again, naturally

<span class="chord" style="color:#fbbf24;">[PUENTE] (🎵 M.D.: La · Fa#)</span>
<span class="chord">D</span>               <span class="chord">F#m</span>
To think that only yesterday
<span class="chord">Am</span>                   <span class="chord">B7sus4</span>  <span class="chord">B7</span>
I was cheerful, bright and gay
<span class="chord">Em</span>                      <span class="chord">Gm</span>
Looking forward to, but who wouldn't do
<span class="chord">D</span>      <span class="chord">D+</span>    <span class="chord">D6</span>       <span class="chord">C#7</span>
The role I was about to play
<span class="chord">F#m7</span>                 <span class="chord">Am</span>       <span class="chord">B7</span>
But as if to knock me down, reality came around
<span class="chord">D</span>           <span class="chord">D7M</span>       <span class="chord">F#m7</span>       <span class="chord">B7</span>
And without so much as a mere touch, cut me into little pieces
<span class="chord">Em</span>         <span class="chord">A7</span>     <span class="chord">D</span>
Leaving me to doubt · Alone again, naturally""",
        "score_b": "",
    },
]

COMMON_KBD_MAP = {
    "001": {"lsb": 0, "pc": 0, "name": "001 Grand Piano"},
    "029": {"lsb": 2, "pc": 8, "name": "029 Harmonica"},
    "048": {"lsb": 4, "pc": 7, "name": "048 Solo Violin"},
    "051": {"lsb": 5, "pc": 0, "name": "051 Aco.Guitar"},
    "061": {"lsb": 6, "pc": 0, "name": "061 The Strings"},
    "064": {"lsb": 6, "pc": 3, "name": "064 Strings"},
    "066": {"lsb": 6, "pc": 5, "name": "066 Oct.Strings"},
    "091": {"lsb": 9, "pc": 0, "name": "091 Grd.Accordion"},
    "095": {"lsb": 9, "pc": 4, "name": "095 Horns&Ens."},
    "101": {"lsb": 10, "pc": 0, "name": "101 Tenor Sax"},
    "107": {"lsb": 10, "pc": 6, "name": "107 Flute"},
    "114": {"lsb": 11, "pc": 3, "name": "114 Whistels"},
    "115": {"lsb": 11, "pc": 4, "name": "115 Set 115"},
    "117": {"lsb": 11, "pc": 6, "name": "117 Set 117"},
}

COMMON_STYLE_MAP = {
    "012": {"msb": 32, "lsb": 0, "pc": 11, "name": "012 LightRock 1"},
    "023": {"msb": 32, "lsb": 1, "pc": 6, "name": "023 Slow Ballad"},
    "041": {"msb": 32, "lsb": 2, "pc": 8, "name": "041 Love Ballad"},
    "042": {"msb": 32, "lsb": 2, "pc": 9, "name": "042 NaturalBeat"},
    "043": {"msb": 32, "lsb": 2, "pc": 10, "name": "043 Celtic Bld"},
    "052": {"msb": 32, "lsb": 3, "pc": 3, "name": "052 Unpl.SlRock"},
    "054": {"msb": 32, "lsb": 3, "pc": 5, "name": "054 Slow Waltz1"},
    "093": {"msb": 32, "lsb": 5, "pc": 12, "name": "093 Pop Shuffle"},
    "154": {"msb": 32, "lsb": 9, "pc": 9, "name": "154 New Age"},
    "171": {"msb": 32, "lsb": 10, "pc": 10, "name": "171 ChaCha Funk"},
    "172": {"msb": 32, "lsb": 10, "pc": 11, "name": "172 Latin Rock"},
    "174": {"msb": 32, "lsb": 10, "pc": 13, "name": "174 Beguine 1"},
}


def render_song(s):
    style_btns = "\n".join(
        f'            <button class="hud-style-btn{" active-style" if act else ""}" data-style="{code}" onclick="activarEstilo(\'{code}\', this)" style="background:{"linear-gradient(180deg, #0284c7 0%, #0369a1 100%)" if act else "#1e293b"}; color:{"#fff" if act else "#cbd5e1"}; border:1px solid {"#38bdf8" if act else "#475569"}; padding:5px 11px; min-height:32px; border-radius:7px; font-weight:800; font-size:0.78rem; cursor:pointer; touch-action:manipulation;">{lbl}</button>'
        for code, lbl, act in s["styles"]
    )
    sound_btns = "\n".join(
        f'            <button class="hud-sound-btn{" active-sound" if act else ""}" data-sound="{code}" onclick="cargarKeyboardSet(\'{code}\', this)" style="background:{"linear-gradient(180deg, #d97706 0%, #b45309 100%)" if act else "#1e293b"}; color:{"#fff" if act else "#cbd5e1"}; border:1px solid {"#f59e0b" if act else "#475569"}; padding:5px 10px; min-height:32px; border-radius:7px; font-weight:800; font-size:0.76rem; cursor:pointer; touch-action:manipulation;">{lbl}</button>'
        for code, lbl, act in s["sounds"]
    )
    default_sound = s["sounds"][0][0]
    import json
    kbd_json = json.dumps(COMMON_KBD_MAP, ensure_ascii=False)
    style_json = json.dumps(COMMON_STYLE_MAP, ensure_ascii=False)

    has_key_b = bool(s.get("key_b_label"))
    key_btns_portada = f'<button class="key-btn active-key" data-key="a" onclick="abrirPartituraEnTono(\'a\', this)" style="flex:1; min-width:220px; padding:16px 20px; font-size:1.05rem;">{s["key_a_label"]} · Abrir Atril ➔</button>'
    if has_key_b:
        key_btns_portada += f'\n            <button class="key-btn" data-key="b" onclick="abrirPartituraEnTono(\'b\', this)" style="flex:1; min-width:220px; padding:16px 20px; font-size:1.05rem;">{s["key_b_label"]} · Abrir Atril ➔</button>'

    key_btns_hud = f'<button class="key-btn active-key" data-key="a" onclick="cambiarTonalidad(\'a\', this)" style="padding:5px 10px; min-height:32px; font-size:0.76rem; border-radius:7px;">{s["key_a_label"]}</button>'
    if has_key_b:
        key_btns_hud += f'\n            <button class="key-btn" data-key="b" onclick="cambiarTonalidad(\'b\', this)" style="padding:5px 10px; min-height:32px; font-size:0.76rem; border-radius:7px;">{s["key_b_label"]}</button>'

    html = f"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <title>{s['num']}. {s['title']} - Korg EK-50</title>
    <style>
        * {{ box-sizing: border-box; margin: 0; padding: 0; }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            background: #000000; color: #f8fafc; padding: 18px 14px 60px; line-height: 1.5;
            -webkit-tap-highlight-color: transparent;
        }}
        .container {{ max-width: 920px; margin: 0 auto; }}
        .top-bar {{ display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px; margin-bottom: 18px; padding-bottom: 12px; border-bottom: 1px solid #1e293b; }}
        .btn-back {{ display: inline-flex; align-items: center; gap: 6px; padding: 9px 15px; border-radius: 10px; background: #1e293b; color: #38bdf8; text-decoration: none; font-weight: 800; font-size: 0.9rem; border: 1px solid #334155; }}
        .section-box {{ background: #0b0f17; border: 1px solid #1e293b; border-radius: 14px; padding: 18px; margin-bottom: 18px; }}
        .btn-open-score {{ width: 100%; padding: 16px 20px; border-radius: 14px; border: 2px solid #38bdf8; background: linear-gradient(135deg, #0369a1 0%, #0284c7 100%); color: #ffffff; font-size: 1.12rem; font-weight: 900; cursor: pointer; touch-action: manipulation; box-shadow: 0 6px 24px rgba(56,189,248,0.35); }}
        .key-switch-row {{ display: flex; gap: 10px; justify-content: center; flex-wrap: wrap; margin-bottom: 14px; }}
        .key-btn {{ padding: 10px 18px; border-radius: 10px; font-weight: 900; font-size: 0.92rem; cursor: pointer; border: 1px solid #475569; background: #1e293b; color: #cbd5e1; touch-action: manipulation; }}
        .key-btn.active-key {{ background: linear-gradient(135deg, #059669 0%, #047857 100%); color: #ffffff; border-color: #34d399; box-shadow: 0 0 14px rgba(52,211,153,0.4); }}
        .lyrics-box {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; white-space: pre-wrap; color: #f8fafc; font-size: 1.05rem; line-height: 1.75; }}
        .chord {{ color: #38bdf8; font-weight: 900; }}
    </style>
</head>
<body>
<div class="container">
    <div class="top-bar">
        <a href="REPERTORIO_KORG_EK50.html?v=218" class="btn-back">⬅️ Volver al Repertorio</a>
        <div>
            <h1 style="font-size:1.6rem; font-weight:900;">{s['icon']} {s['num']}. {s['title']}</h1>
            <p style="font-size:0.9rem; color:#94a3b8;">{s['artist']} · <a href="{s['url']}" target="_blank" rel="noopener" style="color:#38bdf8;">Cifra Club Original ↗</a></p>
        </div>
    </div>

    <div class="section-box" style="border-color:#38bdf8;">
        <div class="key-switch-row" style="margin-bottom:0;">
            {key_btns_portada}
        </div>
        <div id="midi-status" style="font-size:0.84rem; color:#94a3b8; margin-top:12px; text-align:center;">Pulsa una tonalidad para abrir la partitura a pantalla completa y conectar el Korg EK-50.</div>
        <div id="log-midi" style="font-size:0.8rem; color:#64748b; margin-top:4px; text-align:center;"></div>
    </div>
</div>

<div id="modal-partitura-fullscreen" style="display:none; position:fixed; top:0; left:0; width:100vw; height:100vh; background:#000000; z-index:999999; flex-direction:column;">
    <a href="REPERTORIO_KORG_EK50.html?v=218" title="Volver al Repertorio (R)" style="position:fixed; top:max(6px, env(safe-area-inset-top)); left:8px; z-index:1000006; width:32px; height:32px; border-radius:8px; background:rgba(30,41,59,0.95); color:#38bdf8; border:1px solid #38bdf8; display:flex; align-items:center; justify-content:center; font-weight:900; font-size:0.95rem; text-decoration:none;">R</a>
    <button id="btn-close-score-modal" onclick="cerrarPartituraPantallaCompleta(this)" title="Cerrar (X)" style="position:fixed; top:max(6px, env(safe-area-inset-top)); right:8px; z-index:1000006; width:32px; height:32px; border-radius:8px; background:rgba(127,29,29,0.95); color:#fecaca; border:1px solid #ef4444; display:flex; align-items:center; justify-content:center; font-weight:900; font-size:0.95rem; cursor:pointer;">X</button>

    <div id="hud-top-fixed" style="position:fixed; top:max(6px, env(safe-area-inset-top)); left:50%; transform:translateX(-50%); z-index:1000005; background:rgba(11,15,23,0.96); backdrop-filter:blur(16px); -webkit-backdrop-filter:blur(16px); border:1px solid rgba(56,189,248,0.55); border-radius:12px; padding:7px 12px; display:flex; flex-direction:column; align-items:center; gap:5px; box-shadow:0 10px 30px rgba(0,0,0,0.85); max-width:calc(100vw - 90px); width:max-content; pointer-events:auto; touch-action:manipulation;">
        <!-- LÍNEA 1: ESTILOS + BOTONES DE TONALIDAD + RESET KORG -->
        <div style="display:flex; align-items:center; gap:5px; justify-content:center; width:100%; flex-wrap:wrap;">
{style_btns}
            {key_btns_hud}
            <button onclick="desbloquearKorgEK50(this)" style="background:#7c2d12; color:#fed7aa; border:1px solid #f97316; padding:5px 9px; min-height:32px; border-radius:7px; font-weight:800; font-size:0.75rem; cursor:pointer;">⚡ Reset Korg</button>
        </div>

        <!-- LÍNEA 2: SONIDOS (MSB 33) -->
        <div style="display:flex; align-items:center; gap:5px; justify-content:center; width:100%; flex-wrap:wrap;">
{sound_btns}
        </div>

        <!-- LÍNEA 3 (2 COLUMNAS COMPACTAS): REVERB, CHORUS, TONO, COLA, VIBRATO + RESET -->
        <div class="hud-fx-row-group" style="display:grid; grid-template-columns:repeat(2, minmax(0, auto)); gap:4px 16px; justify-content:center; align-items:center; width:100%;">
            <div style="display:flex; align-items:center; gap:5px; justify-content:flex-start;">
                <span style="color:#a78bfa; font-weight:800; font-size:0.72rem; min-width:54px;">REVERB:</span>
                <button class="hud-reverb-btn active-reverb" data-reverb="100" onclick="cambiarReverb(100, this)" style="background:linear-gradient(180deg, #7c3aed 0%, #5b21b6 100%); color:#fff; border:1px solid #a78bfa; padding:3px 9px; min-height:26px; border-radius:6px; font-weight:800; font-size:0.72rem; cursor:pointer;">⛪ 100</button>
                <button class="hud-reverb-btn" data-reverb="127" onclick="cambiarReverb(127, this)" style="background:#1e293b; color:#cbd5e1; border:1px solid #475569; padding:3px 9px; min-height:26px; border-radius:6px; font-weight:800; font-size:0.72rem; cursor:pointer;">🌌 127</button>
            </div>
            <div style="display:flex; align-items:center; gap:5px; justify-content:flex-start;">
                <span style="color:#38bdf8; font-weight:800; font-size:0.72rem; min-width:56px;">COLA:</span>
                <button class="hud-fx-btn active-fx" data-fx="cola" data-val="64" onclick="aplicarEfectoMidi('cola', 0x48, 64, this)" style="background:#0284c7; color:#fff; border:1px solid #38bdf8; padding:3px 9px; min-height:26px; border-radius:6px; font-weight:800; font-size:0.72rem; cursor:pointer;">Normal</button>
                <button class="hud-fx-btn" data-fx="cola" data-val="85" onclick="aplicarEfectoMidi('cola', 0x48, 85, this)" style="background:#1e293b; color:#cbd5e1; border:1px solid #475569; padding:3px 9px; min-height:26px; border-radius:6px; font-weight:800; font-size:0.72rem; cursor:pointer;">Larga 85</button>
            </div>
            <div style="display:flex; align-items:center; gap:5px; justify-content:flex-start;">
                <span style="color:#34d399; font-weight:800; font-size:0.72rem; min-width:54px;">CHORUS:</span>
                <button class="hud-fx-btn active-fx" data-fx="chorus" data-val="0" onclick="aplicarEfectoMidi('chorus', 0x5D, 0, this)" style="background:#059669; color:#fff; border:1px solid #34d399; padding:3px 8px; min-height:26px; border-radius:6px; font-weight:800; font-size:0.72rem; cursor:pointer;">Off</button>
                <button class="hud-fx-btn" data-fx="chorus" data-val="35" onclick="aplicarEfectoMidi('chorus', 0x5D, 35, this)" style="background:#1e293b; color:#cbd5e1; border:1px solid #475569; padding:3px 8px; min-height:26px; border-radius:6px; font-weight:800; font-size:0.72rem; cursor:pointer;">35</button>
                <button class="hud-fx-btn" data-fx="chorus" data-val="80" onclick="aplicarEfectoMidi('chorus', 0x5D, 80, this)" style="background:#1e293b; color:#cbd5e1; border:1px solid #475569; padding:3px 8px; min-height:26px; border-radius:6px; font-weight:800; font-size:0.72rem; cursor:pointer;">80</button>
            </div>
            <div style="display:flex; align-items:center; gap:5px; justify-content:flex-start;">
                <span style="color:#f472b6; font-weight:800; font-size:0.72rem; min-width:56px;">VIBRATO:</span>
                <button class="hud-fx-btn active-fx" data-fx="vib" data-val="0" onclick="aplicarEfectoMidi('vib', 0x01, 0, this)" style="background:#db2777; color:#fff; border:1px solid #f472b6; padding:3px 9px; min-height:26px; border-radius:6px; font-weight:800; font-size:0.72rem; cursor:pointer;">Off</button>
                <button class="hud-fx-btn" data-fx="vib" data-val="32" onclick="aplicarEfectoMidi('vib', 0x01, 32, this)" style="background:#1e293b; color:#cbd5e1; border:1px solid #475569; padding:3px 9px; min-height:26px; border-radius:6px; font-weight:800; font-size:0.72rem; cursor:pointer;">Suave 32</button>
            </div>
            <div style="display:flex; align-items:center; gap:5px; justify-content:flex-start;">
                <span style="color:#fbbf24; font-weight:800; font-size:0.72rem; min-width:54px;">TONO:</span>
                <button class="hud-fx-btn" data-fx="tono" data-val="48" onclick="aplicarEfectoMidi('tono', 0x4A, 48, this)" style="background:#1e293b; color:#cbd5e1; border:1px solid #475569; padding:3px 8px; min-height:26px; border-radius:6px; font-weight:800; font-size:0.72rem; cursor:pointer;">48</button>
                <button class="hud-fx-btn active-fx" data-fx="tono" data-val="64" onclick="aplicarEfectoMidi('tono', 0x4A, 64, this)" style="background:#d97706; color:#fff; border:1px solid #fbbf24; padding:3px 8px; min-height:26px; border-radius:6px; font-weight:800; font-size:0.72rem; cursor:pointer;">64</button>
                <button class="hud-fx-btn" data-fx="tono" data-val="88" onclick="aplicarEfectoMidi('tono', 0x4A, 88, this)" style="background:#1e293b; color:#cbd5e1; border:1px solid #475569; padding:3px 8px; min-height:26px; border-radius:6px; font-weight:800; font-size:0.72rem; cursor:pointer;">88</button>
            </div>
            <div style="display:flex; align-items:center; gap:5px; justify-content:flex-start;">
                <button onclick="resetEfectosMidi(this)" style="background:#334155; color:#f8fafc; border:1px solid #64748b; padding:3px 12px; min-height:26px; border-radius:6px; font-weight:800; font-size:0.72rem; cursor:pointer;">🔄 Reset FX</button>
            </div>
        </div>
    </div>

    <div id="modal-score-scroll-container" style="width:100vw; height:100vh; overflow-y:auto; -webkit-overflow-scrolling:touch; padding-top:max(225px, calc(env(safe-area-inset-top) + 215px)); padding-bottom:80px; box-sizing:border-box; background:#000000; display:flex; flex-direction:column; align-items:center;">
        <div id="score-view-a" style="max-width:880px; width:94%; margin:0 auto; background:#0a0e17; border:1px solid #1e293b; border-radius:12px; padding:22px 28px;" class="lyrics-box">
<span class="chord" style="font-size:1.12rem; color:#38bdf8; display:block; margin-bottom:10px;">[{s['num']}. {s['title'].upper()} · {s['key_a_label'].upper()}]</span>
{s['score_a']}
        </div>
        <div id="score-view-b" style="display:none; max-width:880px; width:94%; margin:0 auto; background:#0a0e17; border:1px solid #1e293b; border-radius:12px; padding:22px 28px;" class="lyrics-box">
<span class="chord" style="font-size:1.12rem; color:#34d399; display:block; margin-bottom:10px;">[{s['num']}. {s['title'].upper()} · {s['key_b_label'].upper()}]</span>
{s['score_b']}
        </div>
    </div>
</div>

<div id="smart-dim-overlay" onclick="despertarPantallaManual(event)" style="display:none; position:fixed; inset:0; background:rgba(0,0,0,0.92); z-index:2000000; opacity:0; pointer-events:none; transition:opacity 1.2s; flex-direction:column; align-items:center; justify-content:center; touch-action:manipulation;">
    <div style="background:rgba(15,23,42,0.95); border:2px solid #38bdf8; border-radius:20px; padding:22px 34px; text-align:center;">
        <div style="font-size:2.6rem; margin-bottom:8px;">🌙</div>
        <div style="font-size:1.2rem; font-weight:900; color:#ffffff;">Atenuador Inteligente Activo (5 min)</div>
        <div style="margin-top:14px; display:inline-block; background:#0284c7; color:#fff; font-weight:800; font-size:0.86rem; padding:9px 20px; border-radius:10px;">👆 Toca para reactivar</div>
    </div>
</div>

<script>
    let midiAccessInstance = null, midiOutput = null, conectandoMIDI = false, dimTimer = null, wakeLockObj = null;
    var CANONICAL_KBD_MAP = {kbd_json};
    const CANONICAL_STYLE_MAP = {style_json};

    function cambiarTonalidad(key, btn = null) {{
        if (btn) dispararDestelloBoton(btn);
        document.querySelectorAll('.key-btn').forEach(b => {{
            b.classList.toggle('active-key', b.getAttribute('data-key') === key);
        }});
        document.getElementById('score-view-a').style.display = (key === 'a') ? 'block' : 'none';
        document.getElementById('score-view-b').style.display = (key === 'b') ? 'block' : 'none';
    }}
    function dispararDestelloBoton(el) {{ if (!el) return; el.style.transform = 'scale(0.95)'; setTimeout(() => {{ el.style.transform = 'scale(1)'; }}, 140); }}
    function habilitarNoSleep() {{ if ('wakeLock' in navigator && !wakeLockObj) navigator.wakeLock.request('screen').then(w => {{ wakeLockObj = w; }}).catch(() => {{}}); }}
    function obtenerSalidasDisponibles() {{ if (!midiAccessInstance || !midiAccessInstance.outputs) return []; const r = []; midiAccessInstance.outputs.forEach(p => r.push(p)); return r; }}
    function bindPorts() {{
        const outputs = obtenerSalidasDisponibles();
        const korg = outputs.find(o => o && o.name && (o.name.toLowerCase().includes('ek-50') || o.name.toLowerCase().includes('korg') || o.name.toLowerCase().includes('usb')));
        midiOutput = korg || outputs[0] || null;
        const t = document.getElementById('midi-status');
        if (t) {{ t.innerHTML = midiOutput ? `🟢 Conectado: <b>${{midiOutput.name}}</b>` : '🟡 Korg no detectado por USB'; t.style.color = midiOutput ? '#10b981' : '#f59e0b'; }}
        return midiOutput;
    }}
    async function conectarMIDI() {{
        if (conectandoMIDI) return midiOutput; conectandoMIDI = true;
        if (!navigator.requestMIDIAccess) {{ conectandoMIDI = false; return null; }}
        try {{ midiAccessInstance = await navigator.requestMIDIAccess({{ sysex: true }}).catch(() => navigator.requestMIDIAccess({{ sysex: false }})); conectandoMIDI = false; midiAccessInstance.onstatechange = () => bindPorts(); return bindPorts(); }}
        catch(e) {{ conectandoMIDI = false; return null; }}
    }}
    async function enviarMidiGlobal(bytes) {{
        if (!midiOutput && (!midiAccessInstance || obtenerSalidasDisponibles().length === 0)) await conectarMIDI();
        if (midiOutput) {{ try {{ midiOutput.send(bytes); return true; }} catch(e) {{}} }}
        let ok = false; obtenerSalidasDisponibles().forEach(p => {{ try {{ p.send(bytes); ok = true; }} catch(e) {{}} }}); return ok;
    }}
    async function activarEstilo(codigo, btn = null) {{
        if (btn) dispararDestelloBoton(btn); habilitarNoSleep();
        document.querySelectorAll('.hud-style-btn').forEach(b => {{
            const act = String(b.getAttribute('data-style')) === String(codigo);
            b.classList.toggle('active-style', act);
            b.style.background = act ? 'linear-gradient(180deg, #0284c7 0%, #0369a1 100%)' : '#1e293b';
            b.style.color = act ? '#ffffff' : '#cbd5e1'; b.style.borderColor = act ? '#38bdf8' : '#475569';
        }});
        const info = CANONICAL_STYLE_MAP[String(codigo)] || {{ msb: 32, lsb: Math.floor((parseInt(codigo, 10) - 1) / 16), pc: (parseInt(codigo, 10) - 1) % 16 }};
        await enviarMidiGlobal([0xFC]); await new Promise(r => setTimeout(r, 40));
        await enviarMidiGlobal([0xBF, 0x00, info.msb]); await enviarMidiGlobal([0xBF, 0x20, info.lsb]); await enviarMidiGlobal([0xCF, info.pc]);
    }}
    window.reverbActual = 100;
    async function cargarKeyboardSet(codigo, btn = null) {{
        if (btn) dispararDestelloBoton(btn); habilitarNoSleep();
        document.querySelectorAll('.hud-sound-btn').forEach(b => {{
            const act = String(b.getAttribute('data-sound')) === String(codigo);
            b.classList.toggle('active-sound', act);
            b.style.background = act ? 'linear-gradient(180deg, #d97706 0%, #b45309 100%)' : '#1e293b';
            b.style.color = act ? '#ffffff' : '#cbd5e1'; b.style.borderColor = act ? '#f59e0b' : '#475569';
        }});
        const numStr = String(codigo).padStart(3, '0'), num = parseInt(codigo, 10);
        const info = CANONICAL_KBD_MAP[numStr] || {{ lsb: Math.floor((num - 1) / 10), pc: (num - 1) % 10 }};
        await enviarMidiGlobal([0xB0, 0x00, 33]); await enviarMidiGlobal([0xB0, 0x20, info.lsb]); await enviarMidiGlobal([0xC0, info.pc]);
        await new Promise(r => setTimeout(r, 40));
        await enviarMidiGlobal([0xBF, 0x00, 33]); await enviarMidiGlobal([0xBF, 0x20, info.lsb]); await enviarMidiGlobal([0xCF, info.pc]);
        await new Promise(r => setTimeout(r, 40));
        [0, 1, 2, 3].forEach(ch => {{ enviarMidiGlobal([0xB0 | ch, 0x07, 122]); enviarMidiGlobal([0xB0 | ch, 0x0B, 127]); enviarMidiGlobal([0xB0 | ch, 0x5B, window.reverbActual]); }});
    }}
    async function cambiarReverb(valor, btn = null) {{
        window.reverbActual = valor; if (btn) dispararDestelloBoton(btn);
        document.querySelectorAll('.hud-reverb-btn').forEach(b => {{
            const act = parseInt(b.getAttribute('data-reverb'), 10) === valor;
            b.style.background = act ? 'linear-gradient(180deg, #7c3aed 0%, #5b21b6 100%)' : '#1e293b';
            b.style.color = act ? '#ffffff' : '#cbd5e1'; b.style.borderColor = act ? '#a78bfa' : '#475569';
        }});
        [0, 1, 2, 3, 15].forEach(ch => enviarMidiGlobal([0xB0 | ch, 0x5B, valor]));
    }}
    const FX_COLORS = {{ chorus: {{ bg: '#059669', border: '#34d399' }}, tono: {{ bg: '#d97706', border: '#fbbf24' }}, cola: {{ bg: '#0284c7', border: '#38bdf8' }}, vib: {{ bg: '#db2777', border: '#f472b6' }} }};
    async function aplicarEfectoMidi(tipo, ccHex, valor, btn = null) {{
        if (btn) dispararDestelloBoton(btn); const col = FX_COLORS[tipo];
        document.querySelectorAll(`.hud-fx-btn[data-fx="${{tipo}}"]`).forEach(b => {{
            const act = parseInt(b.getAttribute('data-val'), 10) === valor;
            b.style.background = act ? col.bg : '#1e293b'; b.style.color = act ? '#ffffff' : '#cbd5e1'; b.style.borderColor = act ? col.border : '#475569';
        }});
        [0, 1, 2, 3, 15].forEach(ch => enviarMidiGlobal([0xB0 | ch, ccHex, valor]));
    }}
    async function resetEfectosMidi(btn = null) {{
        if (btn) dispararDestelloBoton(btn);
        await cambiarReverb(100); await aplicarEfectoMidi('chorus', 0x5D, 0); await aplicarEfectoMidi('tono', 0x4A, 64); await aplicarEfectoMidi('cola', 0x48, 64); await aplicarEfectoMidi('vib', 0x01, 0);
    }}
    async function desbloquearKorgEK50(btn = null) {{
        if (btn) dispararDestelloBoton(btn);
        for (let ch = 0; ch < 16; ch++) {{ enviarMidiGlobal([0xB0 | ch, 120, 0]); enviarMidiGlobal([0xB0 | ch, 123, 0]); enviarMidiGlobal([0xB0 | ch, 121, 0]); enviarMidiGlobal([0xB0 | ch, 7, 127]); enviarMidiGlobal([0xB0 | ch, 11, 127]); }}
        await new Promise(r => setTimeout(r, 60)); await cargarKeyboardSet('{default_sound}');
    }}
    function abrirPartituraEnTono(key, btn = null) {{
        cambiarTonalidad(key, btn);
        abrirPartituraPantallaCompleta(btn);
    }}
    function abrirPartituraPantallaCompleta(btn = null) {{
        if (btn) dispararDestelloBoton(btn); habilitarNoSleep();
        const m = document.getElementById('modal-partitura-fullscreen'); if (m) {{ m.style.display = 'flex'; document.body.style.overflow = 'hidden'; }}
        resetDimTimer(); conectarMIDI().catch(() => {{}});
    }}
    function cerrarPartituraPantallaCompleta(btn = null) {{
        if (btn) dispararDestelloBoton(btn);
        const m = document.getElementById('modal-partitura-fullscreen'); if (m) {{ m.style.display = 'none'; document.body.style.overflow = ''; }}
        resetDimTimer();
    }}
    function resetDimTimer() {{
        if (dimTimer) clearTimeout(dimTimer);
        const ov = document.getElementById('smart-dim-overlay');
        if (ov) {{ ov.style.display = 'none'; ov.style.opacity = '0'; ov.style.pointerEvents = 'none'; }}
        dimTimer = setTimeout(() => {{ if (ov) {{ ov.style.display = 'flex'; void ov.offsetWidth; ov.style.opacity = '1'; ov.style.pointerEvents = 'auto'; }} }}, 5 * 60 * 1000);
    }}
    function despertarPantallaManual(e) {{ if (e) e.stopPropagation(); resetDimTimer(); }}
    ['touchstart', 'mousedown', 'pointerdown', 'keydown', 'scroll'].forEach(evt => window.addEventListener(evt, () => resetDimTimer(), {{ passive: true }}));
</script>
</body>
</html>
"""
    return html


def main():
    for s in SONGS:
        out_path = os.path.join(BASE_DIR, s["filename"])
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(render_song(s))
        print(f"[OK] {s['filename']}")


if __name__ == "__main__":
    main()
