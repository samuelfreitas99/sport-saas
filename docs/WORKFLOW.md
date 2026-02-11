# Workflow

## Regras Anti-Código-Desconectado

### Doc-First e Contract-First

1. **Doc-First**: Todas as mudanças devem ser documentadas antes de qualquer código ser escrito.
2. **Contract-First**: Todos os endpoints devem ser definidos no arquivo `contracts/openapi.yaml` antes de qualquer implementação de backend.

### Checklist de PR

1. Documentação atualizada?
2. Contrato (OpenAPI) atualizado?
3. Testes adicionados ou atualizados?
4. Auditoria e logs?

### Padrão de Pastas por Domínio

- `auth`: Autenticação
- `organizations`: Organizações
- `sports_center`: Locais Esportivos
- `reservations`: Reservas
- `casual_group`: Grupos Casual
- `marketplace`: Mercado
- `audit`: Auditoria

### Proibição de Arquivos Órfãos

- Todos os arquivos devem pertencer a um domínio específico.
