# 🔔 Teams Notifications - Notificações Proativas

## 📋 Visão Geral

Sistema completo de notificações proativas que permite configurar via **interface web** quais jobs devem notificar em quais canais do Teams.

### ✨ Características

- ✅ **Configuração 100% via Web** - Não precisa editar código
- ✅ **Múltiplos canais** - Configure quantos canais quiser (PROD, TEST, DEV, etc.)
- ✅ **Mapeamento flexível** - Job específico, padrões ou regras
- ✅ **Filtros inteligentes** - Só notifica o que você quer
- ✅ **Rate limiting** - Evita spam
- ✅ **Horários silenciosos** - Não incomoda fora do horário
- ✅ **Testes em 1 clique** - Teste notificações direto da interface

---

## 🚀 Instalação Rápida

### 1. Aplicar Migration

```bash
alembic upgrade head
```

### 2. Acessar Interface Admin

Abra no navegador: `https://seu-servidor.com/admin/teams-notifications`

### 3. Configurar Primeiro Canal

1. Clique em **"➕ Adicionar Canal"**
2. Preencha:
   - **Nome:** PROD
   - **Webhook URL:** (criar no Teams - veja abaixo)
   - **Ícone:** 🚨
   - **Cor:** #FF0000

### 4. Criar Webhook no Teams

**No canal PROD do Teams:**
1. Canal → **"..."** → **"Workflows"**
2. **"Post to a channel when webhook request is received"**
3. Copiar URL que aparece
4. Colar na interface do Resync

### 5. Testar

Clique no botão **"🧪 Testar"** ao lado do canal.

Se aparecer mensagem no Teams = ✅ Funcionando!

---

## 🎯 Casos de Uso

### Caso 1: Job Específico → Canal Específico

**Cenário:** Job `PAYROLL_DAILY` sempre notifica no canal PROD

**Configuração:**
1. Ir em **"Mapeamentos de Jobs"**
2. Clicar **"➕ Adicionar Mapeamento"**
3. Preencher:
   - **Job:** `PAYROLL_DAILY`
   - **Canal:** PROD
4. Salvar

**Resultado:** Quando `PAYROLL_DAILY` tiver ABEND → Notifica canal PROD ✅

---

### Caso 2: Padrão de Jobs → Canal

**Cenário:** Todos os jobs que começam com `PROD_` vão para canal PROD

**Configuração:**
1. Ir em **"Regras de Padrões"**
2. Clicar **"➕ Adicionar Regra"**
3. Preencher:
   - **Padrão:** `PROD_*`
   - **Tipo:** glob
   - **Canal:** PROD
   - **Prioridade:** 100
4. Salvar

**Resultado:** 
- `PROD_BACKUP` → Canal PROD ✅
- `PROD_ETL` → Canal PROD ✅
- `TEST_BACKUP` → Não notifica PROD ❌

---

### Caso 3: Múltiplos Canais

**Cenário:** 
- Jobs PROD → Canal "🚨 PROD"
- Jobs TEST → Canal "⚠️ TEST"
- Jobs DEV → Canal "ℹ️ DEV"

**Configuração:**

**1. Criar 3 canais:**
```
Canal: 🚨 PROD (webhook do canal #prod-alerts)
Canal: ⚠️ TEST (webhook do canal #test-alerts)
Canal: ℹ️ DEV (webhook do canal #dev-alerts)
```

**2. Criar regras:**
```
Padrão: PROD_*  → 🚨 PROD (Prioridade: 100)
Padrão: TEST_*  → ⚠️ TEST (Prioridade: 90)
Padrão: DEV_*   → ℹ️ DEV (Prioridade: 80)
Padrão: *       → ℹ️ DEV (Prioridade: 0) [Fallback]
```

**Resultado:**
- `PROD_PAYROLL` → 🚨 PROD
- `TEST_ETL` → ⚠️ TEST
- `DEV_CLEANUP` → ℹ️ DEV
- `UNKNOWN_JOB` → ℹ️ DEV (fallback)

---

### Caso 4: Seus Exemplos

**Job `xxxaaa` → Canal PROD:**
1. Mapeamentos → Adicionar
2. Job: `xxxaaa`, Canal: PROD

**Job `xxxbbb` → Canal TEST:**
1. Mapeamentos → Adicionar
2. Job: `xxxbbb`, Canal: TEST

**Pronto!** ✅

---

## ⚙️ Configurações Avançadas

### Filtros de Status

**Seção: Configurações**

Escolha quais status geram notificações:
- ☑️ ABEND
- ☑️ ERROR
- ☑️ FAILED
- ☐ WARNING
- ☐ SUCCESS

**Resultado:** Só notifica os selecionados.

---

### Horários Silenciosos

**Evita notificações fora do horário de trabalho**

```
Habilitar: ☑️ Sim
Início: 22:00
Fim: 07:00
```

**Resultado:** Nenhuma notificação entre 22h e 7h.

---

### Rate Limiting

**Evita spam quando job fica em loop de ABENDs**

```
Habilitar: ☑️ Sim
Máximo por job: 5
Janela de tempo: 60 minutos
```

**Resultado:** Máximo 5 notificações do mesmo job por hora.

---

### Canal Padrão (Fallback)

**Quando job não tem regra específica**

```
Canal padrão: ℹ️ DEV
```

**Resultado:** Jobs sem regra vão para DEV.

---

### Mention em Mensagens Críticas

**Adiciona @mention em ABENDs**

```
Habilitar: ☑️ Sim
Texto: @Operations
```

**Resultado:** Notificações de ABEND incluem "@Operations" no início.

---

## 📊 Interface Admin

### Dashboard Principal

```
┌─────────────────────────────────────────┐
│   📊 Estatísticas                       │
│                                         │
│   [5] Canais    [4] Ativos             │
│   [23] Notificações Hoje                │
│   [2] Falhas Hoje                       │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│   📢 Canais                             │
│                                         │
│   🚨 PROD      [Ativo]   [🧪 Testar]    │
│   ⚠️ TEST      [Ativo]   [🧪 Testar]    │
│   ℹ️ DEV       [Ativo]   [🧪 Testar]    │
│                                         │
│   [➕ Adicionar Canal]                  │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│   🎯 Mapeamentos de Jobs                │
│                                         │
│   PAYROLL_DAILY → PROD     [🗑️]         │
│   BACKUP_MAIN → PROD       [🗑️]         │
│   ETL_TEST → TEST          [🗑️]         │
│                                         │
│   [➕ Adicionar Mapeamento]             │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│   📋 Regras de Padrões                  │
│                                         │
│   PROD_* → PROD (glob)     [🗑️]         │
│   TEST_* → TEST (glob)     [🗑️]         │
│   *BACKUP* → PROD (glob)   [🗑️]         │
│                                         │
│   [➕ Adicionar Regra]                  │
└─────────────────────────────────────────┘
```

---

## 🧪 Testando

### Teste 1: Testar Canal

1. Interface admin → Canais
2. Clicar **"🧪 Testar"** no canal desejado
3. Verificar se chegou no Teams

### Teste 2: Simular ABEND

```python
from resync.core.job_event_notifier import notify_job_event

# Simular ABEND
await notify_job_event({
    'job_name': 'TEST_JOB_123',
    'status': 'ABEND',
    'instance_name': 'PROD_TWS',
    'return_code': 12,
    'error_message': 'Disk full',
    'timestamp': '2024-12-26 14:30:00'
})
```

Verificar se notificação chegou no canal correto.

---

## 🔍 Como Funciona (Fluxo)

```
Job xxxaaa tem ABEND
    ↓
Monitor detecta evento
    ↓
Chama: notify_job_event(job_data)
    ↓
TeamsNotificationManager:
    1. Verifica filtros (status, horários, rate limit)
    2. Busca canal: xxxaaa está mapeado? → PROD
    3. Cria Adaptive Card
    4. Envia para webhook do canal PROD
    ↓
Mensagem aparece no Teams canal PROD:
┌────────────────────────────────┐
│ 🚨 🚨 JOB ABEND               │
│                                │
│ Job: xxxaaa                    │
│ Canal: PROD                    │
│ Status: ABEND                  │
│ Instância: PROD_TWS            │
│ Return Code: 12                │
│ Timestamp: 14:30:00            │
│                                │
│ [🔍 Ver no Resync]             │
└────────────────────────────────┘
```

---

## 📁 Estrutura de Arquivos

```
resync/
├── core/
│   ├── database/models/
│   │   └── teams_notifications.py ......... Models (canais, regras, etc.)
│   ├── teams_notifier.py .................. Core logic
│   └── job_event_notifier.py .............. Integração monitor
│
├── api/routes/admin/
│   └── teams_notifications_admin.py ....... Admin API
│
├── templates/admin/
│   └── teams_notifications.html ........... Interface web
│
├── static/
│   ├── js/admin/
│   │   └── teams_notifications.js ......... Frontend JS
│   └── css/admin/
│       └── teams_notifications.css ........ CSS
│
└── alembic/versions/
    └── 20241226_0002_teams_notifications.py  Migration
```

---

## 🎯 Prioridade de Regras

Ordem de verificação:

1. **Mapeamento específico** (maior prioridade)
   - `xxxaaa` → PROD

2. **Regras de padrões** (por prioridade)
   - Prioridade 100: `PROD_*` → PROD
   - Prioridade 90: `TEST_*` → TEST
   - Prioridade 0: `*` → DEV

3. **Canal padrão** (fallback)
   - Se nada acima: DEV

**Exemplo:**

Job `PROD_BACKUP`:
1. Não tem mapeamento específico ❌
2. Verifica regras:
   - `PROD_*` (prioridade 100) ✅ MATCH!
   - Envia para canal PROD

Job `UNKNOWN_JOB`:
1. Não tem mapeamento ❌
2. Não bate em nenhuma regra ❌
3. Usa canal padrão: DEV ✅

---

## 💡 Dicas e Boas Práticas

### ✅ DO

- Configure canal padrão (fallback)
- Use prioridades nas regras (100, 90, 80...)
- Teste cada canal antes de usar
- Habilite rate limiting
- Use horários silenciosos

### ❌ DON'T

- Não crie regras conflitantes
- Não notifique SUCCESS (muito spam)
- Não configure > 10 canais (difícil gerenciar)
- Não esqueça de testar

---

## 🎉 Resumo

**Implementação Completa:**
- ✅ 8 arquivos criados
- ✅ Database models
- ✅ Core logic
- ✅ Admin API
- ✅ Interface web
- ✅ Migration
- ✅ Testes em 1 clique

**Você pode:**
- ✅ Adicionar canais via web
- ✅ Mapear jobs específicos
- ✅ Criar regras de padrões
- ✅ Configurar filtros
- ✅ Testar notificações
- ✅ Ver estatísticas
- ✅ Ver logs

**100% configurável via interface web!** 🎯
