# Funcionalidades de Playwright

## Funcionalidades de PLAYWRIGHT

- Siempre utilizar las funcionalidades provistas por Playwright por sobre javascript, python u otros.
- Por ejemplo la obtención de texto:

```python
texto = page.locator("h1").text_content()
```

- Preferir siempre los métodos nativos de Playwright para interacción con elementos.
- Utilizar las esperas implícitas de Playwright en lugar de sleep() o wait().
- Aprovechar las assertions de Playwright para validaciones.
