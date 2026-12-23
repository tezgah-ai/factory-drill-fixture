# factory-drill-fixture

AI-native yazılım fabrikasının deneme projesi. Fabrikanın kuralları ve kodu: [`tezgah-ai/factory-policy`](https://github.com/tezgah-ai/factory-policy).

Bu repoda iş şöyle yürür:

1. Bir insan **Intent** issue'su açar (`intent` label'ı).
2. Intent agent bir OpenSpec change'i yazar ve spec PR'ı açar. `intent-lint` change'i mekanik olarak kontrol eder.
3. Product rolü spec PR'ını onaylar (nokta 1).
4. Test writer acceptance test'leri ve unit test'leri yazar; testler ürün kodundan önce kırmızı olmalıdır (valid red).
5. Coder kodu yazar. Verifier testlerin spec'e sadakatini, code reviewer kodu inceler.
6. `gate-policy` ve `ci` geçince PR merge olur, test environment'a deploy edilir ve change arşivlenir.

| Yol | Sahibi |
| :-- | :-- |
| `openspec/changes/<id>/` | intent agent (spec) |
| `openspec/specs/`, `openspec/changes/archive/` | archive job |
| `acceptance/<capability>/`, `services/*/tests/` | test writer |
| `services/*/src/` | coder |
| geri kalan her şey (`factory.yaml`, `.github/`, `deploy/`, `acceptance/conftest.py`) | insanlar |

## Yerelde çalıştırma

```bash
python -m pip install pytest
python -m pytest services/api/tests
python deploy/adapter.py deploy --env preview-local --commit local
PREVIEW_URL=http://127.0.0.1:8101 python -m pytest acceptance
python deploy/adapter.py destroy --env preview-local
```

<!-- merge queue denemesi (2026-12-23) -->
