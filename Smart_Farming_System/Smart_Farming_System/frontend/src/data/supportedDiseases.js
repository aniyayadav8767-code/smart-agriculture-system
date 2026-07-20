// Supported Plant Pathogens configuration for future AI integration

export const supportedDiseases = [
  { 
    id: 'healthy', 
    name: 'Healthy Leaf Features', 
    severity: 'Low', 
    description: 'Foliage exhibits normal green pigmentation, intact leaf veins, and clean stomata contours.' 
  },
  { 
    id: 'cercospora', 
    name: 'Cercospora Leaf Spot', 
    severity: 'Medium', 
    description: 'Circular brown lesions with light centers on lower leaf surfaces.' 
  },
  { 
    id: 'anthracnose', 
    name: 'Anthracnose Fruit/Leaf Rot', 
    severity: 'High', 
    description: 'Sunken dark spot halos affecting leaves and developing green chilli pods.' 
  },
  { 
    id: 'bacterial_wilt', 
    name: 'Bacterial Wilt', 
    severity: 'High', 
    description: 'Sudden wilting of leaves without yellowing, caused by vascular pathogen blockage.' 
  }
];

export default supportedDiseases;
