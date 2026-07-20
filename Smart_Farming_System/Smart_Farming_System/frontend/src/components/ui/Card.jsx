import React from 'react';
import { motion } from 'framer-motion';

export default function Card({ 
  children, 
  className = '', 
  animate = true,
  hover = false
}) {
  const CardContainer = animate ? motion.div : 'div';
  
  const motionProps = animate ? {
    initial: { opacity: 0, y: 15 },
    animate: { opacity: 1, y: 0 },
    transition: { duration: 0.3 }
  } : {};

  return (
    <CardContainer
      {...motionProps}
      className={`
        p-6 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 rounded-3xl shadow-sm
        ${hover ? 'hover:shadow-lg dark:hover:shadow-slate-950/20 hover:scale-[1.01] transition-all duration-300' : ''}
        ${className}
      `}
    >
      {children}
    </CardContainer>
  );
}
