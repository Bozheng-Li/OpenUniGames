<p align="center">
  <img src="assets/logo.png" width="160" alt="Origami Campus">
</p>

<h1 align="center">Origami Campus</h1>

<p align="center">
  English · <a href="README.zh.md">Chinese</a>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-PolyForm%20Noncommercial-blue" alt="License: PolyForm Noncommercial 1.0.0"></a>
  <img src="https://img.shields.io/badge/Unity-6000.7.1f1-black" alt="Unity 6000.7.1f1">
  <img src="https://img.shields.io/badge/campuses-6-e53c2a" alt="Six campuses">
  <img src="https://img.shields.io/badge/WebGL-playable-173451" alt="WebGL build included">
</p>

<p align="center"><b>Fold a university onto paper, then walk into the pop-up book.</b></p>

**Origami Campus** is an open-source paper university game. The Unity project includes Xiasha, Jiaogong Road and Tonglu at Zhejiang Gongshang University, the University Town Campus of Guangdong University of Technology (GDUT), the Chenggong Campus of Yunnan University (YNU), and the Guangzhou International Campus of South China University of Technology (SCUT). Wander with a paper lantern, join a friend on the local network at Xiasha to fold a broken road into a bridge, or carry a letter through the four seasons.

This folder is its own GitHub repository: [sangcodex/OpenUniGames](https://github.com/sangcodex/OpenUniGames). The official site lives in a separate repository. The Unity project and the Unity WebGL export are both included here.

## Repository layout

| Path | What it is |
| --- | --- |
| [`unity/`](unity) | Unity 6000.7.1f1 project: `Assets/`, `Packages/`, `ProjectSettings/`, and the `Atelier/` art and sound source pipeline. |
| [`web/`](web) | Unity WebGL static export. Open `web/index.html` or serve the folder over HTTP. |
| [`prompts/`](prompts) | Multi-agent production prompts: shared controller prompt in [`prompts/controller/`](prompts/controller), then one folder per school. The first set is [`prompts/zgs/`](prompts/zgs) for Zhejiang Gongshang University. |
| [`assets/`](assets) | Project logo and campus previews. |

## Branches

| Branch | What it holds |
| --- | --- |
| `main` | Playable stable build. |
| `dev` | Playable pull requests land here. After review, merging into `dev` is enough. |
| `ideas` | Ideas and gameplay notes only. These notes are kept for later maintenance and optimization. This branch is not the playable game. |
| `web` | GitHub Pages web preview. |

### Run the web build

Play in the browser: <https://sangcodex.github.io/OpenUniGames/> (published from the `web` branch with GitHub Pages).

`web/` is a static site with no backend, API key, or special headers.

```bash
cd web
python3 -m http.server 8000
# open http://localhost:8000/ in a desktop browser
```

You can also open `web/index.html` directly in desktop Chrome. Keep `Build/`, `StreamingAssets/`, and `Flight.jpg` beside `index.html`. The first load is about 174 MiB and needs WebGL 2 and WebAssembly. In the browser, exploration covers Xiasha, Jiaogong Road, and Tonglu, and the story starts from Xiasha. Duo play over the local network is not available in the browser; use a desktop or mobile build for duo. See [`web/README.md`](web/README.md).

### Open the Unity project

Open [`unity/`](unity) with Unity **6000.7.1f1**. Saved scenes live in `unity/Assets/Scenes/` (`Xiasha`, `Jiaogong`, `Tonglu`, `GdutDxc`, `YnuChenggong`, `ScutGzic`). Build commands are available under the `Foldbook` menu in the Unity Editor. `Library/`, `Logs/`, `UserSettings/`, and local `Build/` output are not tracked.

Start from `Xiasha`, choose **Explore → Domestic universities**, then select a university and campus. To start at a campus gate, open [`GdutDxc.unity`](unity/Assets/Scenes/GdutDxc.unity), [`YnuChenggong.unity`](unity/Assets/Scenes/YnuChenggong.unity), or [`ScutGzic.unity`](unity/Assets/Scenes/ScutGzic.unity) directly. The bundled `web/` preview still covers the original three campuses.

## Watch

- Bilibili: [Origami Campus — Community Edition](https://b23.tv/2rglgu1)
- YouTube: [Origami Campus — Community Edition](https://youtu.be/s-3h1FhwT3I?si=yVH0pckRq0ClDXhS)

## The game

The campus is a sheet of paper that opens like a book. Walking, bridge-folding, boating, and flying still happen on that same sheet.

- **Explore.** Pick a clear day, or let the hour and weather fall at random. Walk with a lantern, enter buildings, collect paper seals, and review the route in the journal.
- **Duo, local network.** One player holds a paper corner while the other joins the far edge. In the duo story, one carries fire and the other carries water.
- **Story.** Leave with a letter, fold the bridges, collect the seasonal seals, and read the reply at the end of the route.
- **One library card.** Choose a paper cat or a paper figure. A scarf, a lantern, and a letter bag travel with you. Footprints stay on the campus where you left them.
- **Paper travel.** Walk with a lantern, ride a paper sword, glide under a paper canopy, fly on a paper crane, sit in a paper plane, or row a paper boat.

The default paper campus and Xiasha offer all three modes. Jiaogong Road, Tonglu, GDUT University Town, YNU Chenggong and SCUT Guangzhou International Campus offer exploration. An overseas campus slot is reserved. Saves stay on the machine. Duo play needs two game instances.

Modes may change later. Scenes are artistic paper models. Characters, sets, and music were made for this project. School names appear as text. Official emblems are not used.

## Six campuses

| Campus | What this sheet holds |
| --- | --- |
| Xiasha | The main stage: the flying gate, glass pyramid, ink lake, flower clock, library, and the seasonal mail route. |
| Jiaogong Road | West library and museum, gardens, gymnasium, the bridge toward the middle campus, then the east campus. |
| Tonglu, Hangzhou College of Commerce | Library, youth square, Keming Lake, teaching clusters, sports halls, and academy housing. |
| GDUT, University Town | Follow Innovation Avenue to Tuanjie Lake, visit the Magic Cube library, then head west to the cricket oval and the student dining halls. |
| YNU, Chenggong | Climb the Longmen steps, spot black swans on Zehu Lake and walk through the flowers on Yunshan to the bell tower and observatory. |
| SCUT, Guangzhou International Campus | Follow the palms to the brick red E3 library with its projecting wings and glazed atrium, pass Zhihe and the clock tower, then cross the covered bridge to the residences. |

[GDUT University Town](unity/Atelier/GdutDxc.md) has 60 map locations and 14 interiors. [YNU Chenggong](unity/Atelier/YnuChenggong.md) has 83 locations and 22 interiors. [SCUT Guangzhou International Campus](unity/Atelier/ScutGzic.md) has 63 locations and 16 interiors. Each of these three campuses has 20 collectible stamps. Use **M** for the map, **F** to enter or leave a building, **E** to collect a stamp and **P** to open the album from the map. At the SCUT landing, press **T** to choose a paper boat.

Zhejiang Gongshang University is the first university model. Other schools can fold their own campuses into the same game.

## Open source, and maintain your own campus

The full source is open so the game can be shared, played, and kept alive.

Students, clubs, and developers in China and overseas are welcome to claim a university and maintain it on their own branch. Keep campus work on that branch. Open the pull request against `dev`. After review, merging into `dev` is enough. Do not submit to `main`.

- `main` keeps the playable stable build and does not receive new submissions
- `dev` receives playable pull requests; after review, that merge is enough
- `ideas` maintains ideas and gameplay notes for later maintenance and optimization; do not put playable campus code there
- Each university or campus stays on its own branch until review is finished
- Do not commit or push to `main`
- Campus maps should stay as separate sheets where possible, so campus selection can later load a campus as a plug-in

### Send a pull request

Pull requests are welcome. Work on a branch, then wait for review:

1. Fork this repository and clone your fork.
2. Pull the latest `dev` from this repository into your fork before you start, and again before you open the pull request.
3. Create your own branch, for example `campus/your-university` for a campus or `fix/topic` for a bug fix.
4. Keep new campus art in the same paper style as the existing campuses: cream paper, folded edges, visible paper thickness, paper trees, and paper buildings.
5. Test the change locally with the Unity project.
6. Push the branch to your fork and open a pull request against `dev` here.
7. Wait for review. After the pull request passes, the maintainer merges it into `dev`. That is enough. Do not submit to `main`.

New campuses, bug fixes, documentation, and translations are all welcome. You can also open a small PR first just to try the workflow.

The `ideas` branch keeps the working notes for later maintenance and optimization: how the current modes play, campus selection, paper style, review, and later gameplay thinking. Read those notes before changing a mode or adding a school. After a playable change lands on `dev`, return to the same notes and update what is still unfinished.

The multi-agent prompts used to make this game are in [`prompts/`](prompts), so other teams can follow the same path and fold their own campus into the game.

## How it was made

The idea comes from origami, and from GPT Astra 6.3.

A playable origami university game was made in one day, from zero, with GPT Prox 20 and five agents working in parallel. The engine is Unity. The first model university is Zhejiang Gongshang University, with three campuses. Later campuses can arrive on their own branches and join `dev` after review. A merge into `dev` is enough; do not submit to `main`. Gameplay ideas stay on the `ideas` branch, so later maintenance can start from the same notes.

## Collaboration, sponsorship, and custom campuses

We hope to work with game studios, and we welcome sponsorship.

The game is planned for storefronts in China and overseas. Studios are welcome to partner, publish, or sponsor. Universities can commission a custom campus sheet for their own grounds, events, or anniversary. In-game ad slots are waiting for partners. Placement and term follow a written agreement.

Email: [aixiasang@163.com](mailto:aixiasang@163.com)

## License

PolyForm Noncommercial 1.0.0, plus a Claude Restriction. Commercial use is not allowed. Claude and Anthropic may not use this work. See [LICENSE](LICENSE).
