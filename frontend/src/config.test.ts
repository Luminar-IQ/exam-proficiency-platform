import { describe, expect, it } from 'vitest';
import { initialDomains, subscriptionTiers } from './config';

describe('platform config', () => {
  it('contains required initial domains', () => {
    expect(initialDomains).toEqual(['NEET', 'JEE', 'Cybersecurity']);
  });

  it('supports free and paid subscriptions', () => {
    expect(subscriptionTiers).toContain('free');
    expect(subscriptionTiers).toContain('paid');
  });
});
