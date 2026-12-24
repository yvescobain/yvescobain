<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img src="assets/hero-light.svg" width="100%" alt="백엔드 엔지니어 yvescobain. 만들고, 배포하고, 계속 운영합니다.">
</picture>

<br>

Java와 Spring으로 서버를 만들고, 배포한 뒤에도 직접 운영합니다. 라이브러리를 고르기 전에 그 안에서 무슨 일이 일어나는지 먼저 확인하는 편이라, 톰캣이 궁금해서 소켓 통신부터 스레드 풀까지 순수 Java로 만들어 보기도 했습니다.

[이메일](mailto:sooinwithsound@gmail.com) &nbsp;·&nbsp; [Velog](https://velog.io/@alwayswithsound/posts) &nbsp;·&nbsp; [Tistory](https://alwayswithsound.tistory.com/) &nbsp;·&nbsp; [solved.ac](https://solved.ac/alwayswithsound)

<br>

### 지금 운영하는 서비스

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/odolog-dark.svg">
  <img src="assets/odolog-light.svg" width="100%" alt="OdoLog. 정비와 주유를 적으면 다음 정비와 연비를 계산하는 앱. odolog.dev 에서 운영 중">
</picture>

- **남의 기록은 있는지도 알 수 없게.** 주소에 무작위 id를 쓰고, 남의 차에는 403이 아니라 404로 답합니다.
- **계산값은 저장하지 않게.** 앞 기록을 고치면 뒤의 연비가 바뀌므로, 읽을 때마다 서버 한곳에서 계산합니다.
- **동시에 고쳐도 깨지지 않게.** 행 잠금으로 막고, 진짜 MariaDB에 요청을 동시에 보내는 테스트로 지킵니다.

`Java 17` `Spring Boot 4` `JPA` `MariaDB` `React` `SwiftUI` &nbsp; [코드](https://github.com/yvescobain/odolog) · [사이트](https://odolog.dev)

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/yeti-dark.svg">
  <img src="assets/yeti-light.svg" width="100%" alt="YETI-125. 방송 상태, 클립, 일정을 모아 보는 팬 아카이브. yeti-125.com 에서 운영 중">
</picture>

- **외부 API가 멈춰도 화면은 그대로.** 치지직 API 응답을 서버에 캐시하고, 실패하면 마지막 목록을 보여 줍니다.
- **한 줄로 배포하고, 실패하면 되돌리게.** 올린 뒤 페이지와 DB 연결을 확인하고, 문제가 있으면 이전 버전으로 돌아갑니다.
- **DB 없이 도는 단위 테스트 333개**로 고칠 때마다 확인합니다.

`Java` `Spring MVC` `MyBatis` `MariaDB` `Tomcat 9` `Nginx` &nbsp; [코드](https://github.com/yvescobain/YETI-125) · [사이트](https://yeti-125.com)

<br>

### 더 만든 것

**[tiny-tomcat](https://github.com/yvescobain/tiny-tomcat)** &nbsp; `Java`<br>
톰캣의 핵심을 외부 라이브러리 없이 구현했습니다. TCP 소켓, HTTP 파싱, 서블릿 구조, 스레드 풀.

**[AutoFinder](https://github.com/yvescobain/AutoFinder)** &nbsp; `Spring Boot` `JPA` `Flask` `scikit-learn` `React`<br>
즐겨찾기를 바탕으로 중고차를 추천합니다. Python 추천 서버를 Spring 백엔드와 연동했습니다.

**[JobBridge](https://github.com/yvescobain/jobbridge-backend)** &nbsp; `Spring Boot` `JPA` `MySQL`<br>
이력서와 채용공고를 이어 주는 취업 플랫폼의 API 서버입니다.

**[CodeSlice](https://github.com/yvescobain/CodeSlice)** &nbsp; `Flutter`<br>
Wi-Fi 비밀번호, 연락처, URL을 QR 코드로 바꾸는 iOS 앱입니다.

<br>

### 다루는 기술

**서버** &nbsp; Java, Spring Boot, Spring MVC, JPA, MyBatis<br>
**데이터** &nbsp; MariaDB, MySQL<br>
**운영** &nbsp; AWS, Linux, Nginx, Tomcat, GitHub Actions<br>
**화면** &nbsp; React, Flutter

<br>

### 코딩 기록

<details>
<summary>시간대, 요일, 언어별 기록 펼치기 (매일 자동 갱신)</summary>

<br>

<!--START_SECTION:waka-->
![Code Time](http://img.shields.io/badge/Code%20Time-616%20hrs%2026%20mins-blue?style=flat)

![Profile Views](http://img.shields.io/badge/Profile%20Views-10-blue?style=flat)

![Lines of code](https://img.shields.io/badge/From%20Hello%20World%20I%27ve%20Written-1.26%20million%20lines%20of%20code-blue?style=flat)

**🐱 My GitHub Data** 

> 📦 237.4 kB Used in GitHub's Storage 
 > 
> 🏆 470 Contributions in the Year 2026
 > 
> 🚫 Not Opted to Hire
 > 
> 📜 14 Public Repositories 
 > 
> 🔑 25 Private Repositories 
 > 
**I'm a Night 🦉** 

```text
🌞 Morning                418 commits         ████░░░░░░░░░░░░░░░░░░░░░   14.50 % 
🌆 Daytime                800 commits         ███████░░░░░░░░░░░░░░░░░░   27.75 % 
🌃 Evening                1268 commits        ███████████░░░░░░░░░░░░░░   43.98 % 
🌙 Night                  397 commits         ███░░░░░░░░░░░░░░░░░░░░░░   13.77 % 
```
📅 **I'm Most Productive on Saturday** 

```text
Monday                   367 commits         ███░░░░░░░░░░░░░░░░░░░░░░   12.73 % 
Tuesday                  329 commits         ███░░░░░░░░░░░░░░░░░░░░░░   11.41 % 
Wednesday                398 commits         ███░░░░░░░░░░░░░░░░░░░░░░   13.81 % 
Thursday                 434 commits         ████░░░░░░░░░░░░░░░░░░░░░   15.05 % 
Friday                   243 commits         ██░░░░░░░░░░░░░░░░░░░░░░░   08.43 % 
Saturday                 668 commits         ██████░░░░░░░░░░░░░░░░░░░   23.17 % 
Sunday                   444 commits         ████░░░░░░░░░░░░░░░░░░░░░   15.40 % 
```


📊 **This Week I Spent My Time On** 

```text
🕑︎ Time Zone: Asia/Seoul

💬 Programming Languages: 
Java                     5 hrs 50 mins       ████████░░░░░░░░░░░░░░░░░   32.23 % 
Markdown                 4 hrs 39 mins       ██████░░░░░░░░░░░░░░░░░░░   25.70 % 
TypeScript               3 hrs 33 mins       █████░░░░░░░░░░░░░░░░░░░░   19.57 % 
Swift                    1 hr 48 mins        ██░░░░░░░░░░░░░░░░░░░░░░░   09.97 % 
JavaScript               52 mins             █░░░░░░░░░░░░░░░░░░░░░░░░   04.84 % 

🔥 Editors: 
Claude Code              14 hrs 25 mins      ████████████████████░░░░░   79.53 % 
IntelliJ IDEA            3 hrs 42 mins       █████░░░░░░░░░░░░░░░░░░░░   20.47 % 

🐱‍💻 Projects: 
odolog                   17 hrs 59 mins      █████████████████████████   99.18 % 
YETI-125                 8 mins              ░░░░░░░░░░░░░░░░░░░░░░░░░   00.82 % 

💻 Operating System: 
Mac                      18 hrs 8 mins       █████████████████████████   100.00 % 
```

**I Mostly Code in Java** 

```text
Java                     21 repos            ████████████░░░░░░░░░░░░░   50.00 % 
Dart                     7 repos             ████░░░░░░░░░░░░░░░░░░░░░   16.67 % 
Swift                    3 repos             ██░░░░░░░░░░░░░░░░░░░░░░░   07.14 % 
HTML                     3 repos             ██░░░░░░░░░░░░░░░░░░░░░░░   07.14 % 
TypeScript               1 repo              █░░░░░░░░░░░░░░░░░░░░░░░░   02.38 % 
```



**Timeline**

![Lines of Code chart](https://raw.githubusercontent.com/yvescobain/yvescobain/main/assets/bar_graph.png)


 Last Updated on 24/12/2026 04:02:57 UTC
<!--END_SECTION:waka-->

</details>

<br>

우송대학교 컴퓨터공학 · 인천<br>
백엔드 포지션과 사이드 프로젝트 협업 모두 열려 있습니다. **[sooinwithsound@gmail.com](mailto:sooinwithsound@gmail.com)**
