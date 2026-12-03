import React from 'react';
import {createRoot} from 'react-dom/client';
import Installer, {ReturnToMvave} from './EliteInstaller';

const app = document.getElementById('app');
if (!app) throw new Error('Installer mount element is missing.');
const Page = app.dataset.mode === 'return' ? ReturnToMvave : Installer;
createRoot(app).render(React.createElement(Page));
