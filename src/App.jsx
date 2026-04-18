import * as React from 'react';
import {
  FaCheckSquare as FullCheckIcon,
  FaRegCheckSquare as CheckIcon,
  FaRegComment as CommentIcon,
  FaRegNewspaper as NewspaperIcon,
} from 'react-icons/fa';

import Details from './components/details';
import FullName from './components/full-name';
import Summary from './components/summary';
import Projects from './components/projects';
import WorkExperience from './components/work-experience';
import Education from './components/education';

import allData from './data';

// A4 page layout:
// ┌─────────────────┬───────────────────────┐
// │ column.left 30% │ column.right 70%      │
// │ contact         │ full name             │
// │ key skills      │ summary               │
// │ additional      │ work experience       │
// │ languages       │ projects              │
// │ interests       │ education             │
// │ certificates    │                       │
// │ publications    │                       │
// └─────────────────┴───────────────────────┘
export default function App() {
  const data = allData.resume;

  return (
    <>
      <div className="page">
        <div className="column left">
          <Details data={data.contact} />
          <Details data={data.keySkills} defaultIcon={<FullCheckIcon />} />
          <Details data={data.additionalSkills} defaultIcon={<CheckIcon />} />
          <Details data={data.languages} defaultIcon={<CommentIcon />} />
          <Details data={data.interests} />
          <Details data={data.certificates} defaultIcon={<NewspaperIcon />} />
          <Details data={data.publications} />
        </div>

        <div className="column right">
          <FullName text={data.fullName} />
          <Summary data={data.summary} />
          <WorkExperience data={data.workExperience} />
          <Projects data={data.projects} />
          <Education data={data.education} />
        </div>
      </div>
    </>
  );
}
