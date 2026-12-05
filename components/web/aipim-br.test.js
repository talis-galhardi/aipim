import { test } from 'node:test';
import assert from 'node:assert/strict';
import { format, check, clean } from './aipim-br.js';

test('cpf', () => {
  assert.equal(check('cpf', '111.444.777-35'), '');
  assert.equal(check('cpf', '111.444.777-34'), 'invalid');
  assert.equal(check('cpf', '111.111.111-11'), 'invalid');
  assert.equal(check('cpf', '111.444.77'), 'incomplete');
  assert.equal(clean('cpf', '111.444.777-35'), '11144477735');
  assert.equal(clean('cpf', '111.444.777-34'), '');
});

test('cnpj, digits only', () => {
  assert.equal(check('cnpj', '11.222.333/0001-81'), '');
  assert.equal(check('cnpj', '11.222.333/0001-82'), 'invalid');
  assert.equal(clean('cnpj', '11.222.333/0001-81'), '11222333000181');
});

test('cnpj, with letters', () => {
  assert.equal(check('cnpj', '12.ABC.340/0101-18'), '');
  assert.equal(check('cnpj', '12.ABC.340/0101-19'), 'invalid');
  assert.equal(clean('cnpj', '12.ABC.340/0101-18'), '12ABC340010118');
});

test('cep', () => {
  assert.equal(check('cep', '01310-100'), '');
  assert.equal(check('cep', '01310'), 'incomplete');
  assert.equal(clean('cep', '01310-100'), '01310100');
});

test('phone', () => {
  assert.equal(check('phone', '(11) 98765-4321'), '');
  assert.equal(check('phone', '(11) 3234-5678'), '');
  assert.equal(check('phone', '(11) 12345-6789'), 'invalid');
  assert.equal(check('phone', '(00) 98765-4321'), 'invalid');
  assert.equal(clean('phone', '+55 (11) 98765-4321'), '11987654321');
});

test('date', () => {
  assert.equal(check('date', '20/11/2026'), '');
  assert.equal(check('date', '31/02/2026'), 'invalid');
  assert.equal(check('date', '20/11'), 'incomplete');
  assert.equal(clean('date', '20/11/2026'), '2026-11-20');
});

test('money', () => {
  assert.equal(format('money', '1234'), 'R$ 1.234');
  assert.equal(format('money', '1234', true), 'R$ 1.234,00');
  assert.equal(clean('money', '1234'), '1234.00');
  assert.equal(clean('money', '1.234,56'), '1234.56');
});
