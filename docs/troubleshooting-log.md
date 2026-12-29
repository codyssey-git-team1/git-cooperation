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