# Troubleshooting Log

> **필수 기재 내용**
> - **참여자:** 팀원 이름과 역할 (전원 최소 1개 시나리오 참여 확인용)
> - **상황:** 어떤 문제가 생겼는지 재현 가능한 설명
> - **시도한 명령·절차:** 실제로 입력한 Git 명령어와 과정
> - **결과 및 주의점:** 실습한 `feature` 브랜치명, 작업 전후 상태 확인 결과(예: `git log --oneline`, `git status`, `git stash list` 등), 필요시 관련 커밋·PR 링크 + 원격 히스토리나 협업에 미치는 영향
> - **선택 이유:** 왜 이 명령어를 골랐는지 (예: `reset` 대신 `revert`를 쓴 이유)

---

## 1. `git commit --amend` (최근 커밋 메시지 수정)
- **참여자:** 정민주(`minju43`)
- **상황:** 로컬 브랜치(`feature/minju-amend`)에서 1번 시나리오 기록을 작성해 커밋했으나, 커밋 메시지에 오타(`amendd`)를 넣어 컨벤션에 맞지 않게 커밋한 상황. 아직 원격(`origin`)에 `push`하기 전이라 최근 커밋 메시지만 깔끔하게 수정하려고 함.
- **시도한 명령·절차:**
```bash
# 1. 최신 main 기준으로 실습 브랜치 생성
git switch main
git pull origin main
git switch -c feature/minju-amend

# 2. 일부러 오타가 들어간 메시지로 커밋 (원격 push 전)
git add docs/troubleshooting-log.md
git commit -m "docs: amendd 실습 기록 추가"

# 3. 수정 전 최근 커밋 해시·메시지 확인
git log -1 --oneline

# 4. 직전 커밋 메시지 수정
git commit --amend -m "docs: troubleshooting-log 1번(amend) 실습 기록 추가"

# 5. 수정 후 커밋 해시·메시지 및 작업 상태 확인
git log -1 --oneline
git status

# 6. 수정 전·후 커밋 간 파일 내용 변동 여부 확인 (로컬 기준)
git diff 0178586 115eef0
```
- **결과 및 주의점:**
  - 실습 브랜치: `feature/minju-amend`
  - 수정 전 (`git log -1 --oneline`): `0178586 (HEAD -> feature/minju-amend) docs: amendd 실습 기록 추가`
  - 수정 후 (`git log -1 --oneline`): `115eef0 (HEAD -> feature/minju-amend) docs: troubleshooting-log 1번(amend) 실습 기록 추가`
  - 파일 내용 비교 (`git diff 0178586 115eef0`): 출력 없음 (두 커밋의 파일 내용은 완전히 동일하며 커밋 메시지와 해시만 변경됨 확인. 단, `0178586`은 `push` 전 로컬 커밋이라 로컬 저장소에서만 비교 가능)
  - 커밋 메시지가 정상 수정되면서 새 커밋 해시로 교체되었고, 작업 트리에는 변경 사항이 남지 않음(`working tree clean`).
  - **주의점:** `git commit --amend`는 기존 커밋을 수정하는 것이 아니라 새 해시의 커밋으로 **덮어쓰는(히스토리 재작성)** 명령이므로, 반드시 원격 저장소에 `push`하기 전 로컬 커밋에만 사용해야 함. 이미 공유된 커밋에 사용하면 팀원 히스토리와 충돌이 발생해 `force push`가 필요해짐.
- **선택 이유:** 커밋에 포함된 파일 변경 내용은 그대로 유지하면서 직전 로컬 커밋 메시지의 오타만 바로잡으면 되는 상황이었기 때문에, 불필요한 추가 커밋을 남기지 않고 히스토리를 깔끔하게 유지할 수 있는 `git commit --amend`를 선택함. (`reset --soft HEAD~1` 후 다시 커밋해도 결과는 같지만, 단순 메시지 수정은 `amend` 한 줄로 끝내는 편이 더 간결함.)

---

## 2. `git reset --soft HEAD~1` (로컬 커밋 취소 + 변경 유지)
- **참여자:** 
- **상황:** 
- **시도한 명령·절차:**
```bash

```
- **결과 및 주의점:** *(예: 실습 브랜치 `feature/...`, 전후 `git log --oneline` 및 `git status`로 HEAD 이동 및 변경 사항 스테이징 유지 확인, 관련 커밋/PR 링크)*
- **선택 이유:** 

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

- **참여자:** 이민재(dlsmfcks) - 실습 및 기록 담당

- **상황:** 작업 중 다른 브랜치로 이동해야 하는 상황을 재현하기 위해
  임시 실습 파일을 생성했습니다. 미완성 작업을 커밋하지 않고
  임시 보관한 뒤 기존 브랜치로 돌아와 복원하는 실습을 진행했습니다.

- **시도한 명령·절차:**

```powershell
# 실습 파일 생성 및 스테이징
Set-Content -Path stash-practice.txt -Value "Git stash practice"
git add stash-practice.txt
git status

# 작업 임시 보관
git stash push -m "stash practice" -- stash-practice.txt
git status
git stash list

# 다른 브랜치로 이동 후 기존 브랜치 복귀
git switch main
git switch feature/minjae-stash

# 임시 보관한 작업 복원
git stash pop "stash@{0}"
git status
git stash list
Get-Content stash-practice.txt

# 실습 파일 정리
git restore --staged stash-practice.txt
Remove-Item stash-practice.txt
git status
```

- **결과 및 주의점:**
  - 실습 브랜치: `feature/minjae-stash`
  - stash 실행 전: `git status`를 통해 실습 파일이 스테이징 영역에
    추가된 상태임을 확인했습니다.
  - stash 실행 후: 실습 파일의 변경 사항이 작업 트리에서 사라지고,
    `git stash list`에 임시 보관 항목이 추가된 것을 확인했습니다.
  - 브랜치 전환: `main` 브랜치로 이동한 뒤
    `feature/minjae-stash` 브랜치로 정상 복귀했습니다.
  - stash pop 실행 후: `stash-practice.txt`가 복원되었으며,
    파일 내용이 `Git stash practice`로 유지되는 것을 확인했습니다.
  - `git stash list`를 통해 복원한 stash 항목이 제거된 것을 확인했습니다.
  - 실습 파일 정리 후 `git status`로 불필요한 변경 사항이 없는지
    확인했습니다.
  - stash는 로컬 작업을 보관하는 기능이므로 원격 저장소의
    커밋 히스토리를 변경하지 않습니다.
  - 스테이징하지 않은 미추적 파일까지 보관하려면 `-u` 옵션이 필요합니다.
  - 작업 복원 시 현재 변경 사항과 충돌할 수 있으므로 주의해야 합니다.

- **선택 이유:** 미완성 작업을 별도의 커밋으로 남기지 않고
  다른 브랜치로 전환하기 위해 git stash를 사용했습니다.
  이후 기존 브랜치로 돌아와 git stash pop으로 작업을 복원함으로써
  불필요한 커밋 없이 작업을 이어갈 수 있습니다.