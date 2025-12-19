import type {SidebarsConfig} from '@docusaurus/plugin-content-docs';

// This runs in Node.js - Don't use client-side code here (browser APIs, JSX...)

/**
 * Creating a sidebar enables you to:
 - create an ordered group of docs
 - render a sidebar for each doc of that group
 - provide next/previous navigation

 The sidebars can be generated from the filesystem, or explicitly defined here.

 Create as many sidebars as you want.
 */
const sidebars: SidebarsConfig = {
  textbookSidebar: [
    'intro',
    'course-overview',
    {
      type: 'category',
      label: 'Part I: Foundations of Physical AI',
      items: [
        'part1/chapter1-introduction-to-physical-ai',
        'part1/chapter2-robotics-fundamentals',
        'part1/chapter3-sensors-and-perception',
        'part1/chapter4-actuators-and-control',
      ],
    },
    {
      type: 'category',
      label: 'Part II: Humanoid Robotics',
      items: [
        'part2/chapter5-humanoid-robot-architecture',
        'part2/chapter6-locomotion-and-balance',
        'part2/chapter7-manipulation-and-grasping',
        'part2/chapter8-human-robot-interaction',
      ],
    },
    {
      type: 'category',
      label: 'Part III: AI for Physical Systems',
      items: [
        'part3/chapter9-machine-learning-for-robotics',
        'part3/chapter10-computer-vision-for-robots',
        'part3/chapter11-navigation-and-mapping',
        'part3/chapter12-reinforcement-learning',
      ],
    },
    {
      type: 'category',
      label: 'Part IV: Advanced Topics',
      items: [
        'part4/chapter13-multi-robot-systems',
        'part4/chapter14-ai-agents-and-robots',
        'part4/chapter15-ethics-and-safety',
        'part4/chapter16-future-of-physical-ai',
      ],
    },
    {
      type: 'category',
      label: 'Appendices',
      items: [
        'appendices/appendix-a-mathematical-foundations',
        'appendices/appendix-b-software-tools',
        'appendices/appendix-c-hardware-platforms',
        'appendices/appendix-d-resources-and-references',
      ],
    },
  ],
};

export default sidebars;
