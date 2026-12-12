# RSiOT Lab 7 — alerts / Terraform / GitOps

Публичный рабочий репозиторий для варианта №27 (StudentID 230259, GitHub afterd1ce).
IaC: Terraform. Приложение: alerts. Namespace: gitops27. Порт: 8107. Реплики: 2.

## Компоненты

- `app/` — HTTP-сервис алертов SmartHome (Python stdlib), 7 модульных тестов, Dockerfile.
- `infra/` — Deployment и Service, которыми управляет Argo CD.
- `.github/workflows/ci.yml` — тесты → SHA-образ в GHCR → коммит нового тега в `infra/`.
- `scripts/update_image.py` — проверенная замена одного image-тега в YAML.
- `argocd/application.yaml` — Application для работы после `terraform apply`.
- `demo-infra/`, `demo-application.yaml` — временное демо для первого автосинка.

**Важно:** в `infra/deployment.yaml` изначально стоит тег `:bootstrap`, которого ещё нет. Первый push каталога `app/` выпустит образ с SHA и заменит тег. Первый пакет GHCR обычно приватный — после публикации сделать `alerts` Public в GitHub → Packages → alerts → Package settings → Change visibility.

## Первый запуск (Windows PowerShell)

1. Установить Terraform: `winget install --exact --id Hashicorp.Terraform`.
2. Создать kind: `kind create cluster --name gitops-lab`.
3. Установить Argo CD (`--server-side --force-conflicts`).
4. Создать публичный репозиторий `afterd1ce/rsiot-gitops-v27`, залить содержимое, ветка `main`.
5. Из `task_07/src/terraform` выполнить `terraform init`, `terraform plan`, `terraform apply`.
6. Запустить демо в `demo`, снять скриншот Synced/Healthy, удалить демо.
7. Дождаться Actions, сделать GHCR `alerts` Public, применить `argocd/application.yaml`.
8. `kubectl -n argocd get applications`, `kubectl -n gitops27 get deploy,pods,svc`.
9. `kubectl -n gitops27 port-forward svc/alerts 8107:8107`; `Invoke-RestMethod http://localhost:8107/version`.

## Эксперименты

- IaC drift: после `terraform apply` руками изменить `alerts-variant-config` (`kubectl -n gitops27 edit cm alerts-variant-config`), затем `terraform plan` показывает diff, `terraform apply` возвращает к HCL.
- Self-heal: `kubectl -n gitops27 delete deploy alerts` → Argo CD возвращает Deployment; скриншоты до/после, дождаться Synced/Healthy.
- Revert: поменять `infra/deployment.yaml` через git (например `replicas: 1`), push, дождаться изменения, затем `git revert <sha>` и push. Argo CD вернёт две реплики.
- Full CI: в `app/server.py` изменить `RELEASE_MESSAGE` на `alerts v2` и в `app/tests/test_alerts.py` ожидаемую строку (если добавишь проверку) — push, проверить Actions → commit бота → Argo CD → `/version` выдаёт `alerts v2`.