// Blueprint mark: three linked nodes inside a drafting frame (architecture = parts and the links between them).
export default function ArchLogo({ width = 46 }: { width?: number }) {
  return (
    <svg width={width * 0.8} height={width * 0.8} viewBox="0 0 48 48" aria-label="CCAR-P Quest" role="img">
      <rect x="3" y="3" width="42" height="42" rx="8" fill="none" stroke="#5ee7ff" strokeWidth="1.6" />
      <path d="M12 34 L24 14 L36 34" fill="none" stroke="#5ee7ff" strokeWidth="1.6" opacity=".6" />
      <path d="M12 34 H36" stroke="#5ee7ff" strokeWidth="1.6" opacity=".6" />
      <circle cx="24" cy="14" r="4.2" fill="#ffb547" />
      <circle cx="12" cy="34" r="4.2" fill="#5ee7ff" />
      <circle cx="36" cy="34" r="4.2" fill="#4ade80" />
    </svg>
  );
}
