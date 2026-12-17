# J873g front USB hotplug after idle

The [Linux #6748 contributor](https://github.com/aurora-silicon/linux/pull/6748) tested `0bf129376e31d9c9768cadce6b07dcb0ba6ce077` on an M6 Mac mini running firmware 27.2 and kernel `7.3.0-aurora-pr6738-j873g-usbhub`.

On stock 7.3.0-17, the front-left port powered a Keychron K1 without enumerating it while both front hubs were suspended. Forcing the USB 2 hub on restored enumeration.

With the change, Apple hubs 05ac:800f and 05ac:8010 and their parent root hubs remained active. The rear Genesys hub still suspended. After 11.5 seconds idle, reconnecting the keyboard to the front-left port enumerated it immediately on 7-1.1.

The keyboard remained available after a timed s2idle wake. Both front hubs stayed active five seconds after wake. The controller logged no errors. Deep sleep stopped at GPU preparation with EBUSY before USB suspend. Front-right insertion and SuperSpeed device enumeration remain unverified.
