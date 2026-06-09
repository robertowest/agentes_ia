# Spec: Inicio de Sesión de Usuario

## Historia de Usuario
Como usuario, quiero poder iniciar sesión para poder acceder a contenido personalizado.

## Contexto
El sistema provee un formulario de inicio de sesión con email y contraseña. Usa el
sistema de autenticación nativo de Django con sesiones persistentes. El proyecto
sigue la estructura `config/` para configuración y `apps/` para todas las
aplicaciones (la lógica de autenticación vivirá en `apps/accounts/`).

## Reglas de Negocio
- Solo usuarios previamente registrados pueden iniciar sesión.
- Las contraseñas se almacenan con PBKDF2+SHA256 (default de Django).
- Máximo 5 intentos fallidos consecutivos antes de bloqueo temporal de cuenta.
- Los mensajes de error no revelan si el email o la contraseña son el campo incorrecto.
- La sesión expira tras 24 horas de inactividad.
- El formulario incluye enlace a recuperación de contraseña.
- No se implementa 2FA en esta iteración.

## Escenarios BDD

### Escenario 1: Inicio de sesión exitoso
**Dado** que el usuario está registrado en el sistema
**Cuando** introduce su email y contraseña correctos y envía el formulario
**Entonces** el sistema crea una sesión válida y redirige al usuario a su página de inicio personalizada

### Escenario 2: Credenciales incorrectas
**Dado** que el usuario accede al formulario de inicio de sesión
**Cuando** introduce un email o contraseña incorrectos
**Entonces** el sistema muestra un mensaje de error genérico sin indicar cuál campo es incorrecto y el usuario permanece en el formulario

### Escenario 3: Bloqueo por intentos fallidos
**Dado** que el usuario ha fallado 5 intentos consecutivos de inicio de sesión
**Cuando** intenta iniciar sesión una vez más
**Entonces** el sistema bloquea temporalmente la cuenta y muestra un mensaje informando del bloqueo

### Escenario 4: Sesión expirada
**Dado** que el usuario inició sesión hace más de 24 horas sin actividad
**Cuando** intenta acceder a una página de contenido personalizado
**Entonces** el sistema redirige al usuario al formulario de inicio de sesión

### Escenario 5: Acceso a contenido protegido sin sesión
**Dado** que el usuario no ha iniciado sesión
**Cuando** intenta acceder directamente a una URL de contenido personalizado
**Entonces** el sistema redirige al formulario de inicio de sesión

### Escenario 6: Inicio de sesión con campos vacíos
**Dado** que el usuario accede al formulario de inicio de sesión
**Cuando** envía el formulario sin completar uno o ambos campos
**Entonces** el sistema muestra errores de validación indicando los campos requeridos y no procesa la autenticación

## Fuera de Alcance
- Registro de nuevos usuarios.
- Autenticación de dos factores (2FA).
- Login con redes sociales (OAuth).
- Gestión de roles y permisos.
- Recuperación de contraseña (mencionada como enlace, pero su flujo es una historia separada).

## Criterios de Aceptación
- [ ] El formulario acepta email y contraseña como campos de entrada.
- [ ] Un usuario registrado puede iniciar sesión con credenciales correctas.
- [ ] Tras login exitoso, el usuario ve su contenido personalizado.
- [ ] Las credenciales incorrectas muestran error genérico sin exponer el campo fallido.
- [ ] Tras 5 intentos fallidos la cuenta queda bloqueada temporalmente.
- [ ] La sesión expira automáticamente a las 24 horas.
- [ ] Las rutas protegidas redirigen a login si no hay sesión activa.
- [ ] El formulario es responsivo y funciona en móvil, tablet y escritorio.
- [ ] El enlace "¿Olvidaste tu contraseña?" está visible en el formulario.

## Notas Técnicas
- Estructura del proyecto: `config/settings.py`, app de auth en `apps/accounts/`.
- Usar `django.contrib.auth` y `django.contrib.sessions` (ya incluidos en Django).
- Configurar `LOGIN_URL`, `LOGIN_REDIRECT_URL` y `SESSION_COOKIE_AGE = 86400` en `config/settings.py`.
- El bloqueo por intentos fallidos puede implementarse con `django-axes` o lógica custom en el modelo de usuario.
- Usar `LoginView` de Django o una vista custom en `apps/accounts/views.py`.
