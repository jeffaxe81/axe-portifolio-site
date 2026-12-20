# Publicação V1.3
Baseline aprovado: workflow 50562112173, commit f987e17b984dcdc788eb82ee555e3333a7f220c1.
Cloudflare Pages: importar jeffaxe81/axe-portifolio-site, branch main, preset None, build `bash scripts/build-pages.sh`, saída `dist`.
Validar preview antes de associar axesistemas.com.br. Preservar registros MX, TXT e subdomínios existentes. Confirmar zona e nameservers atribuídos pela Cloudflare no registrador; não inventar valores. Adicionar domínio em Custom domains e aguardar DNS e certificado ativos. Configurar redirecionamento HTTP para HTTPS. Executar `bash scripts/verify-production.sh` de rede externa. Confirmar DNS com dig NS e A/AAAA, verificar certificado e guardar evidências. Em caso de falha, reverter deployment pelo painel Pages para versão conhecida, ou suspender publicação inicial; não apagar registros de outros serviços.
GO final somente após validação externa. Nenhuma credencial deve ser versionada.
