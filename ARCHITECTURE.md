# Arquitetura CTOS ONE

## Princípios
1. Integração por APIs/adaptadores; não copiar nem embutir ferramentas sem licença.
2. Menor privilégio e autenticação forte.
3. Consentimento e autorização documentados por ativo.
4. Auditoria de operações administrativas e de coleta.
5. Evidências com hash, timestamps e cadeia de custódia.
6. Coleta visível, proporcional e limitada ao escopo autorizado.

## Domínios
- Identity: usuários, sessões e papéis.
- Assets: inventário de dispositivos e redes autorizadas.
- Forensics: ingestão de arquivos e metadados.
- Detection: indicadores defensivos e alertas.
- Integrations: conectores isolados para ferramentas externas.
- Audit: trilha imutável ou append-only de ações.

## Evolução
MVP: API + painel + inventário + auditoria.
V0.2: autenticação OIDC, PostgreSQL e gestão de autorização.
V0.3: ingestão forense com SHA-256, cadeia de custódia e relatórios.
V0.4: aplicativo Flutter com permissões explícitas.
V0.5: adaptadores de ferramentas defensivas e monitoramento de laboratório.
