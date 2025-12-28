# Teams Outgoing Webhook

Documentação completa da implementação do Teams Outgoing Webhook.

## Configuração

Ver TEAMS_WEBHOOK_IMPLEMENTATION.md no root do projeto.

## Endpoints

### Público
- POST /api/teams/webhook - Recebe mensagens do Teams

### Admin
- GET /api/admin/teams-webhook/users - Lista usuários
- POST /api/admin/teams-webhook/users - Cria usuário
- GET /api/admin/teams-webhook/stats - Estatísticas
- GET /api/admin/teams-webhook/audit-logs - Logs

## Segurança

- HMAC-SHA256 validation
- Permission-based access control
- Audit logging
