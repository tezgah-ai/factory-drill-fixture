# Drill: greeting

## Neden

Faz 1'in negatif drill'i.

## Ne değişiyor

API'ye `GET /greeting` endpoint'i eklenir.

## Kullanıcı

Drill script'i.

## Kapsam dışı

- Başka her şey.

## Kısıtlar

Yok

## Başarı kriterleri

Yok

## Etki analizi

### Etkilenen repolar ve sıra

1. `factory-drill-fixture`

### Mevcut durum

- Route'lar `ROUTES` listesindedir: `factory-drill-fixture:services/api/src/app/server.py:1`

### Değişecekler ve eklenecekler

- `GET /greeting` route'u eklenir.

### Etkilenen mevcut acceptance example'ler

- `AC-greeting-001`

### Protected rule'lar

Yok

## Davranış değişiklikleri

- `AC-greeting-001`: bugün `Merhaba, Ada!` → bu işten sonra `Selam, Ada!`
