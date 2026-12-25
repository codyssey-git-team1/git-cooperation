# Troubleshooting Log

> **필수 기재 내용**
> - **참여자:** 팀원 이름과 역할 (전원 최소 1개 시나리오 참여 확인용)
> - **상황:** 어떤 문제가 생겼는지 재현 가능한 설명
> - **시도한 명령·절차:** 실제로 입력한 Git 명령어와 과정
> - **결과 및 주의점:** 실습한 `feature` 브랜치명, 작업 전후 상태 확인 결과(예: `git log --oneline`, `git status`, `git stash list` 등), 필요시 관련 커밋·PR 링크 + 원격 히스토리나 협업에 미치는 영향
> - **선택 이유:** 왜 이 명령어를 골랐는지 (예: `reset` 대신 `revert`를 쓴 이유)

---

## 1. `git commit --amend` (최근 커밋 메시지 수정)
- **참여자:** 
- **상황:** 
- **시도한 명령·절차:**
```bash

```
- **결과 및 주의점:** *(예: 실습 브랜치 `feature/...`, 전후 `git log -1 --oneline`으로 커밋 해시·메시지 변경 확인, 원격 push 전 사용 주의, 관련 커밋/PR 링크)*
- **선택 이유:** 

---

## 2. `git reset --soft HEAD~1` (로컬 커밋 취소 + 변경 유지)
- **참여자:** 김태겸(xorua917)이 실습 시나리오와 검증 조건을 지정했고, AI 도구 Codex가 요청에 따라 Git 명령을 실행하고 결과를 기록했습니다.
- **상황:** 참여자와 상황만 적고 커밋한 뒤 절차와 결과가 빠진 상황을 재현했습니다. 먼저 쓴 두 줄을 유지하면서 나머지 기록까지 한 커밋으로 제출하려고 합니다.
- **시도한 명령·절차:** 최신 `main`에서 `feature/taegyeom-reset-soft` 브랜치를 만들고, 위 두 항목만 편집해 커밋했습니다.

아래는 실습 당시의 명령입니다. 재현할 때는 깨끗한 작업 트리에서 시작하고, 브랜치 생성과 원격 조회에 사용한 이름을 모두 새 이름으로 바꿉니다.

```bash
git switch main
git pull --ff-only origin main
git switch -c feature/taegyeom-reset-soft

# 2번의 참여자와 상황만 작성한 뒤
git add -- docs/troubleshooting-log.md
git commit -m "docs: reset 실습용 참여자와 상황 기록"
git branch --show-current
git log --oneline -3
git status
git rev-parse HEAD
git rev-parse HEAD~1
git diff HEAD~1 HEAD -- docs/troubleshooting-log.md
git fetch origin
git branch -r --contains HEAD
git ls-remote --heads origin refs/heads/feature/taegyeom-reset-soft
```

마지막 두 조회에서 출력이 없었고 GitHub에서도 실습 커밋을 찾을 수 없었습니다.
마지막 커밋이 방금 만든 실습용 커밋이고 부모가 시작 시점의 `main`과 같은지 확인한 뒤에만 다음 단계로 진행했습니다.

```bash
git reset --soft HEAD~1
git log --oneline -3
git status
git diff --cached
git rev-parse HEAD
git diff
git rev-parse ORIG_HEAD
git diff --cached --exit-code ORIG_HEAD -- docs/troubleshooting-log.md
git diff --exit-code -- docs/troubleshooting-log.md
```

- **결과 및 주의점:** 브랜치 이름은 그대로였고 HEAD는 실습 커밋의 부모로 이동했습니다. 인덱스(스테이징 영역)와 작업 트리에는 참여자와 상황 두 줄이 그대로 남았습니다.

| 확인 대상 | 실행 직전 | 실행 직후 |
| --- | --- | --- |
| `HEAD` | `3a6960742677ff65741ae1b7ee5105c03a45f7a6` | `347457740d61772e47f05d6ad3dfab8c250cd019` |
| 인덱스와 HEAD의 차이 | 없음 | `docs/troubleshooting-log.md` 한 파일이 커밋 대기 상태 |
| 작업 트리와 인덱스의 차이 | 없음 | 없음 |

`ORIG_HEAD`는 직전 커밋 `3a69607`을 가리켰습니다. 위의 두 `--exit-code` 검사는 모두 출력 없이 종료 코드 0을 반환했습니다.
첫 검사는 인덱스가 실습 커밋의 파일과 같다는 점을, 두 번째는 작업 트리가 인덱스와 같다는 점을 확인합니다.
실행 전의 커밋 차이와 실행 후의 `git diff --cached` 출력도 바이트 단위로 일치했습니다.

<details>
<summary>실습 전후의 실제 Git 출력 보기</summary>

실행 직전

```text
$ git log --oneline -3
3a69607 docs: reset 실습용 참여자와 상황 기록
3474577 Merge pull request #22 from codyssey-git-team1/feature/minju-troubleshooting-log
994f229 Merge pull request #25 from codyssey-git-team1/feature/ilhyeon-multiply

$ git status
On branch feature/taegyeom-reset-soft
nothing to commit, working tree clean
```

실행 직후

```text
$ git log --oneline -3
3474577 Merge pull request #22 from codyssey-git-team1/feature/minju-troubleshooting-log
994f229 Merge pull request #25 from codyssey-git-team1/feature/ilhyeon-multiply
277a25c docs: troubleshooting-log 결과 및 주의점 작성 가이드 보완

$ git status
On branch feature/taegyeom-reset-soft
Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
	modified:   docs/troubleshooting-log.md

$ git diff --cached --stat
 docs/troubleshooting-log.md | 4 ++--
 1 file changed, 2 insertions(+), 2 deletions(-)
```

</details>

실행 전후에 `git ls-remote --heads origin`으로 확인한 원격 브랜치와 해시는 모두 같았습니다.
실습 커밋은 로컬에서만 만들었으므로 원격 이력에는 영향이 없었습니다. 이미 공유한 커밋에 이 절차를 적용하면 팀원의 이력과 어긋날 수 있습니다.

- **선택 이유:** 기존 두 줄을 곧바로 `git diff --cached`로 검토할 수 있도록 `--soft`를 선택했습니다. 이후에 추가한 절차와 결과는 `git add`로 함께 스테이징해 한 번에 커밋할 수 있습니다.
  - `--mixed`는 HEAD와 인덱스를 부모 커밋에 맞춥니다. 두 줄은 작업 트리에만 남아 다시 스테이징해야 합니다.
  - `--hard`는 작업 트리의 추적 파일까지 부모 커밋에 맞추므로 두 줄이 작업 트리에서도 사라지고 커밋하지 않은 변경을 잃을 수 있습니다.
  - `git revert`는 기존 커밋을 보존하면서 변경을 되돌리는 새 커밋을 만듭니다. 이미 공유한 변경을 취소할 때 적합합니다.

---

## 3. `git revert` (원격에 push된 커밋 취소)
- **참여자:** 
- **상황:** 
- **시도한 명령·절차:**
```bash

```
- **결과 및 주의점:** *(예: 실습 브랜치 `feature/...`, 전후 `git log --oneline`으로 Revert 커밋 생성 및 원격 반영 확인, 협업 히스토리 보호 주의점, 관련 커밋/PR 링크)*
- **선택 이유:** 

---

## 4. `git stash` / `git stash pop` (작업 보관 후 전환)
- **참여자:** 
- **상황:** 
- **시도한 명령·절차:**
```bash

```
- **결과 및 주의점:** *(예: 실습 브랜치 `feature/...`, 전후 `git stash list` 및 `git status`로 보관 목록과 작업 파일 변화 확인, 관련 커밋/PR 링크)*
- **선택 이유:**