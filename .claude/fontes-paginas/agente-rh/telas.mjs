// Agente de RH (2026-12-15): telas desenhadas em SVG para a página do produto. A página do portfólio não tem imagens,
// só marcadores como "[MOCKUP CAPA AGENTE RH]"; o usuário escolheu telas desenhadas até haver prints reais.
// Sem nomes de ferramentas (não confirmados na base) e sem números além do "500+ currículos por dia" (confirmado em 2026-12-15).
// Candidatos só com iniciais. Cores: valores de design-system/tokens.css (ink, rumo, azul-600, success-500, error-400).
//   node .claude/fontes-paginas/agente-rh/telas.mjs <raiz do repositório>
import { writeFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';

const raiz = process.argv[2] || '.';
const dest = join(raiz, 'assets', 'produtos', 'agente-rh');
mkdirSync(dest, { recursive: true });

const C = { b: '#FFFFFF', g50: '#F4F4F4', g100: '#EDEDED', g200: '#E3E3E3', g300: '#CFCFCF', g400: '#A1A1A1', g500: '#858585', g550: '#616161', g700: '#2E2E2E', g800: '#1E1E1E', g900: '#121212', g950: '#050505',
  r500: '#00ACE5', r400: '#33BDEA', r700: '#00759C', az: '#0077CC', ok: '#13C71A', er: '#F2555A' };
const F = 'Inter, Segoe UI, Helvetica, Arial, sans-serif';
const svg = (w, h, corpo, fundo = C.g50) => `<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" font-family="${F}">
<defs><filter id="s" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="10" stdDeviation="14" flood-color="#000" flood-opacity=".14"/></filter></defs>
<rect width="${w}" height="${h}" fill="${fundo}"/>
${corpo}
</svg>
`;
const t = (x, y, s, cor, txt, peso = 400, extra = '') => `<text x="${x}" y="${y}" font-size="${s}" font-weight="${peso}" fill="${cor}"${extra}>${txt}</text>`;
const r = (x, y, w, h, cor, rx = 8, extra = '') => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${rx}" fill="${cor}"${extra}/>`;
const av = (cx, cy, rr, ini, cor = C.r500) => `<circle cx="${cx}" cy="${cy}" r="${rr}" fill="${cor}"/>${t(cx, cy + rr * .36, rr * .9, C.b, ini.replace(/[.\s]/g, ''), 600, ' text-anchor="middle"')}`;
const linhas = (x, y, ws, cor = C.g200, h = 8, gap = 16) => ws.map((w, i) => r(x, y + i * gap, w, h, cor, h / 2)).join('');
const pilula = (x, y, txt, cor, fundo, s = 13) => { const w = txt.length * s * .6 + 24; return r(x, y, w, s + 14, fundo, (s + 14) / 2) + t(x + 12, y + s + 3, s, cor, txt, 600); };

// card de candidato do pipeline
const cand = (x, y, w, ini, cargo, tag, corTag, fundoTag) => `<g filter="url(#s)">${r(x, y, w, 92, C.b, 12)}</g>${av(x + 30, y + 32, 16, ini)}${t(x + 56, y + 29, 15, C.g800, 'Candidato ' + ini, 600)}${t(x + 56, y + 48, 13, C.g500, cargo)}${pilula(x + 18, y + 60, tag, corTag, fundoTag, 11)}`;
const coluna = (x, y, w, h, titulo, n) => r(x, y, w, h, C.g100, 14) + t(x + 18, y + 32, 13, C.g550, titulo.toUpperCase(), 600, ' letter-spacing="1.2"') + pilula(x + w - 50, y + 16, String(n), C.g550, C.g200, 11);

// celular com conversa no WhatsApp
const bal = (x, y, w, linhasTxt, meu, s = 14) => { const h = linhasTxt.length * (s + 6) + 18; return r(x, y, w, h, meu ? '#DCF5FD' : C.b, 12, meu ? '' : ` stroke="${C.g200}"`) + linhasTxt.map((l, i) => t(x + 14, y + 24 + i * (s + 6), s, C.g800, l)).join(''); };
const celular = (x, y, w, h, msgs, titulo = 'Agente de RH', sub = 'online') => {
  let yy = y + 104, out = `<g filter="url(#s)">${r(x, y, w, h, C.g950, 36)}</g>${r(x + 10, y + 10, w - 20, h - 20, '#ECE7DF', 28)}`;
  out += `<path d="M${x + 10} ${y + 38} a28 28 0 0 1 28 -28 h${w - 76} a28 28 0 0 1 28 28 v46 h-${w - 20} z" fill="${C.r700}"/>`;
  out += av(x + 44, y + 58, 17, 'RH', C.r400) + t(x + 72, y + 54, 15, C.b, titulo, 600) + t(x + 72, y + 72, 12, '#CDEFFA', sub);
  for (const [txt, meu] of msgs) { const w2 = Math.min(w - 70, Math.max(...txt.map(l => l.length)) * 7.6 + 30); out += bal(meu ? x + w - 24 - w2 : x + 24, yy, w2, txt, meu, 13); yy += txt.length * 19 + 30; }
  return out;
};

const telas = {
  // desafio 1: pilha de currículos
  'desafio-triagem.svg': svg(758, 280, `
${[0, 1, 2, 3, 4, 5].map(i => `<g transform="rotate(${-8 + i * 3} ${150 + i * 34} 150)" filter="url(#s)">${r(90 + i * 34, 40, 150, 196, C.b, 8)}${r(106 + i * 34, 58, 40, 40, C.g200, 20)}${linhas(154 + i * 34, 64, [70, 50], C.g300)}${linhas(106 + i * 34, 116, [118, 104, 112, 90, 118, 70], C.g200)}</g>`).join('')}
<g filter="url(#s)">${r(470, 70, 240, 140, C.b, 16)}</g>
${t(494, 110, 13, C.g500, 'CURRÍCULOS RECEBIDOS HOJE', 600, ' letter-spacing="1"')}
${t(494, 168, 54, C.g800, '500+', 600)}
${t(494, 194, 13, C.g500, 'numa única vaga')}`, C.g100),

  // desafio 2: candidatos esperando o primeiro contato
  'desafio-contato.svg': svg(758, 280, `
<g filter="url(#s)">${r(70, 30, 618, 220, C.b, 16)}</g>
${t(98, 70, 16, C.g800, 'Candidatos pré-aprovados', 600)}
${[['A. S.', 'Aguardando contato'], ['M. R.', 'Aguardando contato'], ['J. P.', 'Aguardando contato']].map(([ini, st], i) => `${r(98, 92 + i * 50, 562, 40, C.g50, 10)}${av(122, 112 + i * 50, 13, ini, C.g400)}${t(146, 117 + i * 50, 14, C.g700, 'Candidato ' + ini, 600)}${pilula(470, 99 + i * 50, st, '#C4262E', '#FDE4E5', 11)}<circle cx="640" cy="${112 + i * 50}" r="9" fill="none" stroke="${C.g400}" stroke-width="2"/><path d="M640 ${106 + i * 50}v6l4 3" stroke="${C.g400}" stroke-width="2" fill="none" stroke-linecap="round"/>`).join('')}`, C.g100),

  // desafio 3: agenda com conflitos e duplicados
  'desafio-agenda.svg': svg(758, 280, `
<g filter="url(#s)">${r(60, 26, 400, 228, C.b, 16)}</g>
${['SEG', 'TER', 'QUA', 'QUI', 'SEX'].map((d, i) => t(104 + i * 72, 58, 12, C.g500, d, 600, ' letter-spacing="1"')).join('')}
${[0, 1, 2, 3].map(i => `<path d="M84 ${80 + i * 42}H440" stroke="${C.g100}"/>`).join('')}
${r(92, 86, 60, 34, '#DCF5FD', 6)}${r(164, 128, 60, 34, '#DCF5FD', 6)}
${r(236, 90, 60, 50, '#FDE4E5', 6, ` stroke="${C.er}" stroke-width="1.5"`)}${r(250, 112, 60, 50, '#FDE4E5', 6, ` stroke="${C.er}" stroke-width="1.5"`)}
${r(380, 170, 60, 34, '#FDE4E5', 6, ` stroke="${C.er}" stroke-width="1.5"`)}${t(392, 192, 11, '#C4262E', 'sábado?', 600)}
${t(236, 186, 12, '#C4262E', 'Conflito de horário', 600)}
<g filter="url(#s)">${r(490, 50, 210, 84, C.b, 12)}</g>${av(520, 82, 14, 'A. S.')}${t(544, 80, 14, C.g800, 'Candidato A. S.', 600)}${t(544, 98, 12, C.g500, 'Recebido por e-mail')}
<g filter="url(#s)">${r(500, 146, 210, 96, C.b, 12)}</g>${av(530, 182, 14, 'A. S.')}${t(554, 180, 14, C.g800, 'Candidato A. S.', 600)}${t(554, 198, 12, C.g500, 'Recebido pelo site')}${pilula(544, 206, 'Duplicado', '#C4262E', '#FDE4E5', 10)}`, C.g100),

  // solução 1: do currículo ao card do pipeline
  'tela-triagem.svg': svg(1194, 672, `
${r(0, 0, 250, 672, C.b, 0)}<path d="M250 0V672" stroke="${C.g200}"/>
${t(32, 56, 17, C.g800, 'Recrutamento', 600)}
${['Vagas', 'Pipeline', 'Entrevistas', 'Relatórios'].map((m, i) => (i === 1 ? r(20, 82 + i * 44, 210, 36, '#DCF5FD', 8) : '') + t(36, 106 + i * 44, 14, i === 1 ? C.r700 : C.g550, m, i === 1 ? 600 : 400)).join('')}
${t(290, 64, 22, C.g800, 'Novo currículo recebido', 600)}${t(290, 90, 14, C.g500, 'A candidatura chega, o arquivo é guardado e a IA faz a leitura')}
<g filter="url(#s)">${r(290, 130, 250, 330, C.b, 12)}</g>
${r(314, 154, 54, 54, C.g200, 27)}${linhas(384, 162, [120, 90], C.g300, 10, 20)}${linhas(314, 236, [200, 180, 196, 150, 200, 170, 120, 190, 160], C.g200, 8, 22)}
${pilula(314, 420, 'curriculo.pdf', C.g550, C.g100, 12)}
<path d="M566 295h70" stroke="${C.r500}" stroke-width="3" stroke-dasharray="6 6"/><path d="m628 285 12 10-12 10" stroke="${C.r500}" stroke-width="3" fill="none"/>
<g filter="url(#s)">${r(660, 130, 494, 410, C.b, 14)}</g>
${av(700, 176, 22, 'A. S.')}${t(734, 172, 18, C.g800, 'Candidato A. S.', 600)}${t(734, 194, 13, C.g500, 'Assistente administrativo')}${pilula(1030, 160, 'Aderente', C.r700, '#DCF5FD', 12)}
<path d="M684 222H1130" stroke="${C.g100}"/>
${t(684, 254, 12, C.g500, 'RESUMO GERADO PELA IA', 600, ' letter-spacing="1"')}
${['Experiência em rotinas administrativas', 'Disponibilidade para início imediato', 'Mora na região da vaga', 'Requisitos obrigatórios atendidos'].map((l, i) => `<circle cx="694" cy="${283 + i * 34}" r="9" fill="#DCF5FD"/><path d="m689 ${283 + i * 34} 3 3 6-6" stroke="${C.r700}" stroke-width="2" fill="none" stroke-linecap="round"/>${t(714, 288 + i * 34, 15, C.g700, l)}`).join('')}
${t(684, 444, 12, C.g500, 'PRÓXIMA ETAPA', 600, ' letter-spacing="1"')}
${r(684, 460, 200, 44, C.r500, 10)}${t(708, 488, 14, C.b, 'Mover para qualificação', 600)}`, C.g50),

  // solução 2: qualificação pelo WhatsApp e relatório
  'tela-whatsapp.svg': svg(1194, 672, `
${celular(120, 40, 330, 592, [[['Olá, A. S.! Sou o assistente', 'de recrutamento da empresa.'], false], [['Qual é a sua pretensão', 'salarial?'], false], [['A partir do piso da vaga.'], true], [['Quanto tempo de experiência', 'você tem na função?'], false], [['Três anos em escritório', 'de contabilidade.'], true], [['E a sua disponibilidade?'], false], [['Posso começar já.'], true]])}
<g filter="url(#s)">${r(530, 90, 560, 500, C.b, 16)}</g>
${t(564, 140, 20, C.g800, 'Relatório de qualificação', 600)}${pilula(950, 118, 'Concluído', '#0B7A10', '#DDF7DE', 12)}
${av(584, 194, 20, 'A. S.')}${t(616, 190, 16, C.g800, 'Candidato A. S.', 600)}${t(616, 210, 13, C.g500, 'Assistente administrativo')}
<path d="M564 240H1056" stroke="${C.g100}"/>
${[['Pretensão salarial', 'A partir do piso da vaga'], ['Experiência', 'Três anos na função'], ['Disponibilidade', 'Início imediato'], ['Comportamento', 'Respostas claras e objetivas']].map(([k, v], i) => t(564, 276 + i * 56, 12, C.g500, k.toUpperCase(), 600, ' letter-spacing="1"') + t(564, 298 + i * 56, 16, C.g700, v)).join('')}
${r(564, 518, 220, 40, C.r500, 10)}${t(590, 543, 14, C.b, 'Avançar para entrevista', 600)}`, C.g50),

  // solução 3: agenda do recrutador com o horário proposto
  'tela-agenda.svg': svg(1194, 672, `
<g filter="url(#s)">${r(80, 60, 700, 552, C.b, 16)}</g>
${t(112, 108, 20, C.g800, 'Agenda do recrutador', 600)}${t(112, 132, 13, C.g500, 'Só horário comercial, de segunda a sexta')}
${['SEG', 'TER', 'QUA', 'QUI', 'SEX', 'SÁB', 'DOM'].map((d, i) => (i > 4 ? r(186 + i * 82, 156, 76, 420, C.g50, 6) : '') + t(206 + i * 82, 178, 12, i > 4 ? C.g400 : C.g500, d, 600, ' letter-spacing="1"')).join('')}
${['09h', '10h', '11h', '12h', '14h', '15h', '16h', '17h'].map((h, i) => `<path d="M180 ${214 + i * 46}H762" stroke="${C.g100}"/>` + t(112, 219 + i * 46, 12, C.g400, h)).join('')}
${r(190, 220, 70, 40, C.g200, 6)}${r(272, 312, 70, 60, C.g200, 6)}${r(354, 220, 70, 40, C.g200, 6)}${r(436, 404, 70, 40, C.g200, 6)}${r(518, 266, 70, 40, C.g200, 6)}
${r(354, 450, 70, 40, C.r500, 6)}${t(363, 475, 12, C.b, '15h · A. S.', 600)}
<g filter="url(#s)">${r(820, 200, 310, 250, C.b, 16)}</g>
${t(848, 244, 12, C.g500, 'HORÁRIO PROPOSTO PELA IA', 600, ' letter-spacing="1"')}
${t(848, 286, 22, C.g800, 'Quarta, 15h', 600)}${t(848, 312, 14, C.g500, 'Entrevista com o candidato A. S.')}
<path d="M848 340H1102" stroke="${C.g100}"/>
<circle cx="858" cy="370" r="9" fill="#DDF7DE"/><path d="m853 370 3 3 6-6" stroke="#0B7A10" stroke-width="2" fill="none" stroke-linecap="round"/>${t(876, 375, 14, C.g700, 'Agenda livre no horário')}
<circle cx="858" cy="404" r="9" fill="#DDF7DE"/><path d="m853 404 3 3 6-6" stroke="#0B7A10" stroke-width="2" fill="none" stroke-linecap="round"/>${t(876, 409, 14, C.g700, 'Confirmado pelo WhatsApp')}`, C.g50),

  // resultado: tela clara do app do RH no celular, com o funil da vaga e os candidatos de cada etapa (sem números)
  'resultado.svg': svg(358, 448, `
${r(0, 0, 358, 448, C.b, 0)}
${t(24, 30, 12, C.g700, '9:41', 600)}<rect x="300" y="21" width="22" height="10" rx="3" fill="none" stroke="${C.g700}" stroke-width="1.4"/><rect x="302" y="23" width="15" height="6" rx="1.5" fill="${C.g700}"/>
<path d="M24 60h14M24 66h14M24 72h14" stroke="${C.g700}" stroke-width="1.8" stroke-linecap="round"/>
${t(54, 71, 16, C.g800, 'Funil da vaga', 600)}${av(318, 66, 13, 'RH', C.r700)}
${r(24, 94, 310, 64, C.g50, 12)}${t(40, 120, 12, C.g500, 'VAGA ABERTA', 600, ' letter-spacing="1"')}${t(40, 142, 15, C.g800, 'Assistente administrativo', 600)}${pilula(250, 110, 'Ativa', '#0B7A10', '#DDF7DE', 11)}
${[['Triagem pela IA', 268, C.r500], ['Qualificação no WhatsApp', 176, C.r400], ['Entrevista marcada', 96, C.az]].map(([k, w, cor], i) => t(24, 190 + i * 40, 13, C.g700, k, 500) + r(24, 199 + i * 40, 310, 8, C.g100, 4) + r(24, 199 + i * 40, w, 8, cor, 4)).join('')}
<path d="M24 300H334" stroke="${C.g100}"/>
${t(24, 324, 12, C.g500, 'ÚLTIMAS ATUALIZAÇÕES', 600, ' letter-spacing="1"')}
${[['A. S.', 'Entrevista quarta, 15h', 'Agendado', C.r700, '#DCF5FD'], ['C. L.', 'Respondeu no WhatsApp', 'Qualificado', '#0B7A10', '#DDF7DE']].map(([ini, s, tag, cor, fundo], i) => av(40, 352 + i * 42, 14, ini) + t(62, 349 + i * 42, 13, C.g800, 'Candidato ' + ini, 600) + t(62, 366 + i * 42, 11, C.g500, s) + pilula(242, 340 + i * 42, tag, cor, fundo, 10)).join('')}
<path d="M0 412H358" stroke="${C.g100}"/>
${['Vagas', 'Funil', 'Agenda', 'Perfil'].map((m, i) => (i === 1 ? r(18 + i * 84, 420, 70, 22, '#DCF5FD', 11) : '') + t(53 + i * 84, 435, 11, i === 1 ? C.r700 : C.g500, m, i === 1 ? 600 : 500, ' text-anchor="middle"')).join('')}`, C.b),
};

for (const [n, s] of Object.entries(telas)) { writeFileSync(join(dest, n), s); console.log('ok', n); }
